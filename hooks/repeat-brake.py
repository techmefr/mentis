#!/usr/bin/env python3
"""mentis: the same tool call made again and again is refused (PreToolUse, any tool). OPT-IN: active only
where it is wired (hooks/README.md).

A call is the tool name plus its input, without the free-text `description` field. Only an unbroken run
counts: any other call starts the count again, and so does a new prompt when the script is also wired on
UserPromptSubmit. From the MENTIS_REPEAT_LIMIT-th identical call (default 3) it is refused and the agent is
told to use the result it already has; from the MENTIS_REPEAT_STOP-th (default 7) it is told to stop and
report to the person. A refused attempt counts, so insisting reaches the second message.

State is one small file per session and agent in MENTIS_REPEAT_DIR (default ~/.mentis-repeat-brake),
forgotten after 30 minutes of inactivity. MENTIS_REPEAT_EXEMPT takes comma-separated globs, matched against
the tool name and the Bash command, for calls that are meant to repeat (polling a job).

Contract: tool call as JSON on stdin; exit 0 allows, exit 2 blocks and returns stderr to the model.
Fails OPEN on any error: a brake on waste, not a security boundary.
"""
import fnmatch
import hashlib
import json
import os
import sys
import time

TIMEOUT = 30 * 60


def threshold(name, default):
    try:
        value = int(os.environ.get(name, ''))
    except ValueError:
        return default
    return value if value >= 2 else default


def state_path(data):
    root = os.path.expanduser(os.environ.get('MENTIS_REPEAT_DIR') or '~/.mentis-repeat-brake')
    os.makedirs(root, exist_ok=True)
    owner = '{}-{}'.format(data.get('session_id') or 'default', data.get('agent_id') or 'main')
    safe = ''.join(c for c in owner if c.isalnum() or c in '-_')[:128]
    return os.path.join(root, safe + '.json')


def exempt(tool, tool_input):
    globs = [g.strip() for g in os.environ.get('MENTIS_REPEAT_EXEMPT', '').split(',') if g.strip()]
    command = str(tool_input.get('command') or '')
    return any(fnmatch.fnmatch(tool, g) or fnmatch.fnmatch(command, g) for g in globs)


def count_call(path, digest):
    now = time.time()
    count = 0
    try:
        with open(path, encoding='utf-8') as handle:
            state = json.load(handle)
        if state.get('digest') == digest and now - float(state.get('last', 0)) <= TIMEOUT:
            count = int(state.get('count', 0))
    except Exception:
        pass
    count += 1
    with open(path, 'w', encoding='utf-8') as handle:
        json.dump({'digest': digest, 'count': count, 'last': now}, handle)
    return count


def main():
    data = json.loads(sys.stdin.read())
    if data.get('hook_event_name') == 'UserPromptSubmit':
        path = state_path(data)
        if os.path.exists(path):
            os.remove(path)
        return 0
    tool = str(data.get('tool_name') or '')
    tool_input = data.get('tool_input') or {}
    if not tool or exempt(tool, tool_input):
        return 0
    identity = {k: v for k, v in tool_input.items() if k != 'description'}
    digest = hashlib.sha256(json.dumps([tool, identity], sort_keys=True).encode('utf-8')).hexdigest()
    count = count_call(state_path(data), digest)
    limit = threshold('MENTIS_REPEAT_LIMIT', 3)
    stop = max(threshold('MENTIS_REPEAT_STOP', 7), limit)
    if count < limit:
        return 0
    if count >= stop:
        sys.stderr.write(
            'BLOCKED (repeat-brake): the same {} call has now been attempted {} times in a row. Stop. Do not '
            'try it again and do not reword it: tell the person what you were trying to get, what came back and '
            'what you are missing.\n'.format(tool, count))
    else:
        sys.stderr.write(
            'BLOCKED (repeat-brake): identical {} call number {} in a row. Nothing has happened in between, so '
            'use the result you already have, or change the approach and say what you expect to be different.\n'
            .format(tool, count))
    return 2


if __name__ == '__main__':
    try:
        sys.exit(main())
    except Exception:
        sys.exit(0)
