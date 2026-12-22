# Builder core: the trunk shared by the stack implementers

> Read by `niobe`, `apoc`, `ghost`, `sati` and `persephone`. Each agent file holds only its stack rules.

## Before writing
Read the code around the insertion point and the version of the framework in the manifest. A destructive or
irreversible step (a migration that drops or rewrites data, a deletion, a public contract break) stops for the
operator's confirmation first.

## While writing
- Every new behaviour or bug fix gets a test, in the repo's own test framework; a fix shows the test failing
  without it.
- Apply `skills/security-hardening` at each trust boundary, and `skills/accessibility` on anything rendered.
- The smallest diff that does the task: `skills/over-engineering-review`, `skills/safe-refactor`.

## Verifying
Run lint, type check or build, and the tests covering the change. At most 3 attempts on the same failure
(`skills/debug`); then report what fails, with the output. Never loosen an assertion to get green.
