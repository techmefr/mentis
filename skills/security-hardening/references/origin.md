# security-hardening — origin and source stamps

> Provenance of `skills/security-hardening`. Read it when a rule has to be traced back to its source or
> checked for freshness (`skills/source-freshness`), never to apply a rule.

Rewrite of the `security-and-hardening` idea from a market generalist dev skill catalogue, which sat
unwritten in our backlog on the assumption that `seraph` and the native `/security-review` already
covered it. They don't cover the same moment: both look at code that already exists, and neither is
consulted while the boundary is being written. Underlying references are OWASP (Top 10, ASVS) and
OWASP's cheat-sheet guidance on escaping per context. The split enforced here — auth in its own
block, audit in `seraph`, writing-time checks here — is ours, and exists so that three blocks don't
restate the same OWASP list in three places.

Coverage check against OWASP Top 10 (2026-08-10): A02 (cryptographic failures) and A07
(identification/auth failures) stay out deliberately — they're `auth-session-conventions`' boundary, not
this one, per the split above. A09 (logging/monitoring failures) stays out too — that's
`observability-instrumentation`'s boundary. §2.4 (SSRF) was added because A10 was a real gap: the
trust-boundary definition already named "an outbound call with a user-supplied target" but no step
covered it, the one item on this list this block actually owns and hadn't written yet.

**Sectioned and deepened 2026-09-08.** The five inline sections moved to one file each under
`references/` and the router became a table of triggers. No section was added: the five are the shape of
a boundary — what comes in, where it goes, who is allowed, what the diff brings with it, and what you
owe before calling it done. Every section and point number was preserved: `business/data-protection`
cites §3 by number; §2.1 cites §1.3 here for identifiers that cannot be parameterised, and the coverage
check
above cites §2.4 as the SSRF rule it added.

**What the depth adds.** The original was a correct list of writing-time rules with one clause of reason
each. What it did not have is the case where each rule is *skipped* — because none of these fail loudly:
a missing authorisation declaration returns the right data to the developer who wrote it, an
over-inclusive serialiser renders a page that looks correct, and a concatenated query works until the
value changes. The additions that were real absences rather than elaborations:

- **§1**: that the boundary is the right place because it is *enumerable* where the set of inner call
  paths is not, so a scattered check can only be verified by reading everything; that the validated
  value has to be the one used, since re-reading the raw request further down means the guard and the
  use look at two different things; reject-don't-repair, where stripping characters produces something
  that passed validation and was never legal; that binding a request onto a model accepts fields the
  interface never shows — the shape is an allow-list of *fields*, not only of values; that size, count
  and nesting depth are part of the shape; that a value from another system is still untrusted, which is
  the point that gets skipped because the boundary is invisible in the call; and that a validation
  error echoing the rejected value has moved the payload somewhere new.
- **§2**: that the "can't contain user data" cases are exactly where point 1 fails, because the value
  is internal today and becomes a request parameter in the change that adds a filter; that the rule
  extends past HTML to every parser — regex, LDAP, NoSQL filter, log format, header; that escaping on
  input gives a database correct for one destination and wrong in the export; that joining a filename
  onto a directory does not confine it, so the check is on the *resolved* path; the open redirect as an
  output; secrets in URLs being copied into history, proxies, access logs and referrers; that an
  outbound call carries whatever credentials it was given, which is the half of SSRF an IP allowlist
  does not cover; and that a fetched response is untrusted input, size included.
- **§3**: authorising before the work, since a check after the read has already spent it and any early
  return or timing difference in between is an oracle; **default-deny**, without which "every endpoint
  declares its authorisation" is aspirational because nothing detects the one that does not; a
  permission not being a role; authorising the write on the row and not the collection; every *field*
  of a response being subject to the same decision as the endpoint; caller-supplied filters, sorts and
  includes as an authorisation surface; that a queue consumer, job, webhook or websocket message is not
  reached by HTTP middleware at all, and that a webhook's authorisation is signature verification; that
  an unguessable id raises the cost of enumeration and changes nothing about entitlement; and that the
  negative test is the only proof, since a positive one passes identically with no policy at all.
- **§4**: that a file served back is a stored output, so its content type is set from the validated
  type and user content is served as a download or from another origin; that an image, archive or
  document is parsed by a large library before any of your logic — decompression bombs, archive entries
  escaping extraction, external entity resolution; that a committed secret is committed forever and
  rotation is the fix rather than deleting the line; that an environment variable is readable by the
  crash reporter, the debug page and anything printing configuration; that a secret without scope and
  expiry makes rotation an outage, so it is deferred indefinitely; that the **lock file** is the
  inventory and the manifest is the smaller half; that a dependency's install step runs with your
  credentials before any review; and that removing an unused dependency is the cheapest security work
  available.
- **§5**: the distinction the section rests on — an invalid value exercises the validation, a hostile
  one exercises what happens when the validation is wrong; that a test beats a replay because it runs
  again, at the refactor where the guard gets moved; asserting the *absence* rather than the refusal,
  since a status check passes while the body still carries the record; verifying a whitelist by its
  edges; reading what got logged while testing, which is a different exposure from the one under test;
  that a tool's pass is a floor, not a result; and that a skipped replay is a known gap to be named,
  which is what keeps the checkpoint a record rather than a claim.

Router plus sections: 1,030 → 4,144.

**Status.** The sources are unchanged and still stand; the OWASP coverage check of 2026-08-10 is the
last one and remains valid, since nothing in this pass changed which items the block owns. The depth is
ours, written from the failure modes rather than from a source that can be re-checked — which is the
form `seraph` and a reviewer both need, and is not a substitute for the platform hardening this block
explicitly leaves outside the repo.

**Extended 2026-10-02: §6, §7, §8.** The block's earlier scope line sent everything about the browser and
the transport to "infra reality". That was wrong for the part the *application* asks for: a response
header, a cookie attribute, an integrity hash, a `rel` on a link and a debug flag are all set in the
repository, and none of them is enforced by anything unless the code requests it. The three added
sections are the writing-time half of that; certificate lifecycle and strict-transport rollout went to
`devops-conventions` §5.

- **§6** (browser and transport) was written from the primary specifications named at its foot (W3C
  Content Security Policy, Referrer Policy, Subresource Integrity, Permissions Policy and Mixed Content;
  the WHATWG HTML and Fetch standards; the cookie RFC) and OWASP's secure-headers, CSP and CORS cheat
  sheets. The public Front-End-Checklist repository (licence unclear, read 2026-10-02) was used only as a map of which topics people
  forget; no wording was taken from it, and every fact was re-derived from the standards. No header value
  or numeric threshold is recited: the section names the directive and sends the reader to the current
  specification, the form `skills/source-freshness` asks for.
- **§7** (production and abuse) rewrites the production-configuration and rate-limiting ideas of the
  MIT-licensed `affaan-m/ECC` Laravel security skill (read 2026-10-02) as a framework-neutral list, and
  adds the points that skill does not carry: the key a rate limit uses, limits across several copies of
  the application, cost-proportional bounds, error-difference leaks, and observing the deployment rather
  than the repository. The stack mapping at its foot is the only place a framework is named.
- **§8** (client and mobile) rewrites the Vue security rules and the Dart and Flutter security rules of
  the same repository (MIT, read 2026-10-02) into framework-neutral points: URL schemes, dynamic
  component selection, bound styles and event attributes, public build variables on the web side;
  cleartext policy, timeouts, pinning, web views, deep links, exported components, secure windows and
  obfuscation on the mobile side. The pinning trade-off, the "obfuscation is not a control" point and the
  on-device re-authentication point are ours, from the OWASP mobile verification standard.

Not taken: a CAPTCHA vendor recommendation (a runtime dependency on a third-party service, rule B), any
numeric header value or timeout (recited numbers go stale), and the Laravel and Flutter package-specific
code samples (the stack blocks own those).

**Extended, 2026-10-02 (§9, §10).** §9 rewritten from primary sources read that day: RFC 9106 (Argon2
parameter sets and salt guidance), RFC 5116 (nonce distinctness, random key, nonce-reuse consequences for
the Galois/counter mode), NIST SP 800-63B-4 section 3.1.1.2 (verifier length, composition and blocklist
requirements, read from the guideline site), plus the standard-library security guide of the MIT-licensed
`samber/cc-skills-golang` (commit 8e899e2) for the random-generator, constant-time and vetted-primitive
rules. NIST SP 800-38D was fetched but its page only gave the abstract; NIST SP 800-57 (key separation,
cryptoperiod) could not be extracted and is not cited. §10 takes the idea of declaring an assurance level
once from the OWASP mobile verification standard, which is share-alike licensed: idea only, no text. Its
testing guide was not read. Status 🟡; parameter figures go stale, re-read the RFC and the guideline before
relying on them.

**Extended, 2026-10-19 (§11).** Exposed-service pitfalls rewritten from the MIT-licensed OmniRoute project's
inference-posture, environment and guardrail-coverage documents (commit 9ec0bf15, read in session; its
code was not read) and checked against OWASP API Security Top 10 2023, API5 and API8 (read 2026-10-19). The
project documents carry one maintainer's incident report; the points about placeholder passwords, junk
credentials degrading to anonymous, bind-address warnings and plaintext key storage are therefore flagged
"own guidance" in the text, since OWASP's pages do not mention default credentials (API8 was read for that
word and does not contain it). Not taken: any product name, flag, default value or incident detail, the
multi-account and ban-evasion material, and the masking of public client secrets to avoid scanners.
Status 🟡; nothing here was run against a live service by us.

**Extended, 2026-10-21 (§12).** The audit checklist for AI-generated and scaffolded apps, from the AI-generated-code security auditor agent of msitarzewski/agency-agents (MIT, Copyright (c) 2025 AgentLand Contributors, `LICENSE` read 2026-10-21; the repository declares no provenance for its prose), read 2026-10-20. Mechanisms taken: the short repeated failure set, publishable key versus secret, rotation as part of a leaked-secret finding, access rules verified rather than assumed, no authorisation from a client-editable field, model calls rated by the position of untrusted input and the presence of tools, silence on the documented-safe pattern, fingerprinted rescan, no compliance percentage. Rewritten in our own words; its code samples and persona text are not carried. Not verified: which auth metadata field a given provider lets the user edit (flagged in the text), and the repository's claim of how often these failures occur. Status 🟡, never dogfooded; only the agent file was read, not the repository's scanner.

## Verification pass 2026-10-20
No new source was opened for this block in this pass: the points flagged "own guidance" or "re-read before relying" stay unverified. Only the sources already listed above were considered; the OWASP cheat-sheet and API Security pages are share-alike and were not reopened.

## Verification pass 2026-10-20
Opened for the 12 audit point on client-editable metadata: a provider's guide on managing user data. It describes only the user-metadata field and says nothing about which field a signed-in user can edit or about a server-only counterpart, so the "re-read before relying" marker in section 12 stays. For section 11 (exposed services) no permissive or official source was found for the placeholder-password, anonymous-degradation, loopback-bind and plaintext-key points; they stay marked "own guidance". The OWASP cheat-sheet and API Security pages are share-alike and were not reopened. Searched: the standards and guides named above, one provider guide.

## Source and verification pass 2026-10-21
Re-opened: RFC 9106 (section 4: both Argon2id parameter sets, 128-bit salt, 256-bit tag, tuning procedure: match), RFC 5116 (section 2.1 distinct nonces and uniformly random key: match; the nonce-reuse consequence for the Galois/counter mode is now confirmed and its marker dropped), NIST SP 800-63B-4 section 3.1.1.2 (corrected: minimum 15 characters alone or 8 as one of several factors, a maximum of at least 64 characters is a SHOULD, not an accept-at-least-64 requirement; composition rules and the whole-password blocklist match), WHATWG HTML (a `_blank` link implies no-opener unless `rel=opener`; `noreferrer` implies `noopener`: match), W3C Mixed Content (corrected: images, audio and video are upgradeable and the specification has them upgraded, the rest blockable), W3C SRI (CORS is required, sha256/384/512: match), W3C CSP3 (report-only monitors without enforcing: match; `frame-ancestors` and `unsafe-inline` behaviour sections were truncated in the fetch: unverified), W3C Referrer Policy and Permissions Policy (headers and tokens exist: match).
Tally for §6 and §9: 12 points checked, 9 confirmed, 2 corrected, 1 newly confirmed (GCM nonce reuse), 2 unverified (`frame-ancestors` supersedes the framing header; CORS wildcard with credentials, the CORS section of the Fetch standard was truncated). §7, §8, §10, §11, §12 are own guidance or share-alike derived and stay unverified.
Independent verification 2026-10-21: 12 checked, 9 matched, 2 corrected, 2 unverified.
