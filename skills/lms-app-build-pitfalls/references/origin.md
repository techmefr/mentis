# lms-app-build-pitfalls: origin and source stamps

> Provenance of `skills/lms-app-build-pitfalls`. Read it when a rule has to be traced to its source or checked
> for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡.** Written from craft knowledge, then checked on 2026-10-20 against the xAPI specification. Never run by us: no application was built and no test was executed.

## Sources (read date 2026-10-20, restated in our own words, no text copied)

| # | Source | Licence | What it gave |
|---|---|---|---|
| 1 | xAPI specification (`adlnet/xAPI-Spec`, commit `ca782a1`): `xAPI-Data.md` (statement immutability, voiding, registration, timestamp and stored) and `xAPI-Communication.md` (writing a statement with an id already stored) | Apache-2.0: file `LICENSE` read | Immutable learning records, voiding instead of deleting, registration as attempt or session, occurred time versus stored time, conflict on a changed duplicate id |
| 2 | cmi5 specification (`AICC/CMI-5_Spec_Current`, branch `quartz`, commit `0ff5b30`): `cmi5_spec.md` (moveOn values, completed and passed obligations, fetch URL) | Apache-2.0: file `LICENSE` read 2026-10-21 | moveOn values, at most one completed and one passed per registration, one-time fetch URL and session-limited token |
| 3 | W3C Verifiable Credentials Data Model 2.0 (`w3.org/TR/vc-data-model-2.0`), credential status and validity period | W3C document licence (notice page read 2026-10-21), facts only | Status entry for suspension and revocation, start and end of validity |
| 4 | RFC 9557 (IETF), introduction and section on time zone information (`rfc-editor.org/rfc/rfc9557`) | IETF RFC text, facts only | Attaching a zone name to a timestamp; a fixed instant does not follow later zone rule changes |

Neighbouring blocks were read to avoid duplication: `skills/training-objectives-and-formative-assessment-pitfalls`
and `skills/learning-mode-exercise-pitfalls` (designing and checking learning, not building the platform),
`business/learning-development`, `skills/document-file-management-pitfalls`, `skills/file-upload-ui-pitfalls`,
`skills/crm-app-build-pitfalls` (shape model). The overlap check found no block that covers building an LMS, so
a new block was justified.

## Verified
1. §1 points 3, 5 and 6 and §2 point 3 (partly): source 1, as the points now say.

## Corrected
1. §2 point 3: the "none was read" remark now says that only the xAPI specification was read; SCORM, cmi5 and launch
   protocols remain unread.

## Removed
1. **Every numeric threshold, size cap, retention period and pass mark.** None is stated; set them by policy.
2. **Any statement of records, accessibility or certification law.** Not read; method only.
3. **Vendor feature lists** (named LMS products) and the details of packaged-content standards: not used.

## Not verified
1. **Still our own guidance:** versioned courses (§1 point 1), the minimal model (point 2), the completion rule (point 4),
   certificates (point 7), cohort deadlines and zones (point 8), archive and reminders (points 9 and 10), and in §2 visibility,
   enrolment sources, media serving, imports, accessibility, reports, build order and v2 regrets. No permissive LMS
   documentation was identified (searched: the xAPI specification; LMS projects were not opened).
2. **Legal questions** (learner records, erasure, certificate standing) belong to the data-protection owner; this
   is not legal advice.
3. **Nothing was run.** The tests named in the checkpoint were not written or executed.
4. **SCORM, cmi5, learning-tool launch protocols and framework pointers** (Laravel, Nuxt) are short and unchecked;
   re-read before relying.

## Related blocks
`skills/training-objectives-and-formative-assessment-pitfalls`, `business/learning-development`,
`business/data-protection`, `skills/laravel-no-cascade-delete`, `skills/laravel-recognise-state-machine-or-pipeline`.

## Source and verification pass 2026-10-21
Block-level tally: 8 credited facts checked (immutability, voiding, a voiding statement cannot be voided, restoring means a new statement, registration as attempt or session, occurred versus stored time, duplicate id never modifies the stored statement, compare and conflict on a changed duplicate), 8 matched, 0 corrected, 3 newly sourced (completion rule values, certificate status and validity, zone beside instant) plus one launch fact in §2 point 3, 0 removed. Fetches with factual content: 8 (xAPI Data, xAPI Communication, cmi5 spec twice, both licence files, W3C VC, RFC 9557). Still own guidance: everything listed under Not verified above; SCORM and learning-tool launch protocols remain unread.
Independent verification 2026-10-21: 8 checked, 8 matched, 0 corrected, 0 unverified