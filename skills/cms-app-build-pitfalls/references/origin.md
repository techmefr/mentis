# cms-app-build-pitfalls: origin and source stamps

> Provenance of `skills/cms-app-build-pitfalls`. Read it when a rule has to be traced to its source or checked
> for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡.** Written from craft knowledge, then checked on 2026-10-20 against the Payload documentation. Never run by us: no application was built and no test was executed.

## Sources (read date 2026-10-20, restated in our own words, no text copied)

| # | Source | Licence | What it gave |
|---|---|---|---|
| 1 | Payload documentation (`payloadcms/payload`, commit `582c25b`): `docs/versions/overview.mdx`, `docs/versions/drafts.mdx`, `docs/versions/autosave.mdx`, `docs/admin/locked-documents.mdx`, `docs/live-preview/overview.mdx`, `docs/configuration/localization.mdx`, `docs/upload/overview.mdx` | MIT: file `LICENSE.md` read | Status field with three admin states, draft saves without required checks, unpublish as status change, scheduled publish needing a job worker, document lock with take-over and expiry, versions in a separate collection with author and a per-entry cap, draft reads returning the newest version, live preview in a frame, localised-field conversion losing data, per-locale status, fallback, sizes from the retained original, focal point, restricted file types |
| 2 | RFC 9110 (IETF), section 15.4 redirection, read through a page fetch of the document | IETF RFC text, read for facts only and restated; no sentence copied | 301 and 308 as permanent moves, method change allowed on 301 and kept on 308, clients to detect redirect cycles |
| 3 | RFC 9111 (IETF), section 5.2.2.5 no-store | IETF RFC text, read for facts only and restated; no sentence copied | no-store meaning and its stated limit as a privacy mechanism |
| 4 | Google Search Central, "Robots meta tag, data-nosnippet, and X-Robots-Tag specifications" (`developers.google.com/search/docs/crawling-indexing/robots-meta-tag`) | Google developer documentation, licence page read 2026-10-21: Creative Commons Attribution 4.0 | X-Robots-Tag accepts the same rules as the robots meta tag and is used for non-HTML resources |

Neighbouring blocks were read to avoid duplication: `skills/rich-text-editor-pitfalls`, `skills/astro-images-templates-pitfalls`
(building a site, not the CMS), `skills/admin-back-office-pitfalls`, `skills/document-file-management-pitfalls`,
`skills/search-index-sync-pitfalls`, `skills/i18n-catalog-workflow-pitfalls`, `business/content-creation` and
`business/content-brief-writing-pitfalls` (writing content, not building the system). The overlap check found
no block that covers building a CMS, so a new block was justified.

## Verified
1. §1 points 2, 4, 5 and 6 and §2 point 1: source 1, as the points now say.
2. Second pass 2026-10-20: §1 point 8 (permanent redirect, cycle detection by clients) against source 2; §2 point 1 (no-store meaning and limit) against source 3. The chain check and the no-index header were not checked.

## Corrected
1. None: no earlier statement contradicted the source.

## Removed
1. **Every numeric threshold, size cap, revision retention period and cache lifetime.** None is stated; set them
   by policy.
2. **Any statement of copyright, privacy or accessibility law.** Not read; method only.
3. **Vendor feature lists** (named CMS products): not used.

## Not verified
1. **Still our own guidance:** three-step model changes (§1 point 1), the minimal model (point 3), media records (point 7), slugs
   and redirects (point 8), locales (point 9), archive (point 10), and in §2 unpublish propagation, roles, approval, rich text,
   delivery API, derived navigation, import, accessibility, build order and v2 regrets. No other permissive CMS
   documentation was identified (searched: the Payload documentation tree).
2. **Legal questions** (media rights, personal data in content, accessibility duties) belong to the relevant
   owner; this is not legal advice.
3. **Nothing was run.** The tests named in the checkpoint were not written or executed.
4. **Framework pointers** (Laravel, Nuxt) are short and unchecked; re-read before relying.

## Related blocks
`skills/rich-text-editor-pitfalls`, `skills/admin-back-office-pitfalls`, `skills/document-file-management-pitfalls`,
`skills/laravel-no-cascade-delete`, `skills/crm-app-build-pitfalls`.

## Source and verification pass 2026-10-21
Block-level tally: 18 credited facts checked (status field, three admin states, draft save without required checks, unpublish as status change, scheduled publish needing a job worker, document lock with view and take-over and expiry and per-collection switch-off, separate versions collection, per-entry cap, draft read returning the newest version, live preview frame and postMessage, 301/308 semantics, POST-to-GET on 301, cycle detection, no-store meaning, no-store privacy limit), 18 matched, 0 corrected, 5 newly sourced (localised-field conversion, per-locale status, fallback, upload derivatives and focal point and restricted types, X-Robots-Tag), 0 removed. Fetches with factual content: 9 (five Payload pages at the pinned commit plus localization and upload, RFC 9110, RFC 9111, Google robots page). Still own guidance: everything under Not verified above (the chain check on redirects stays our own).
Independent verification 2026-10-21: 18 checked, 18 matched, 0 corrected, 0 unverified