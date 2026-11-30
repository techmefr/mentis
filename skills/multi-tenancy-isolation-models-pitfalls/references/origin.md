# multi-tenancy-isolation-models-pitfalls: origin and source stamps

> Provenance of `skills/multi-tenancy-isolation-models-pitfalls`. Read it when a rule has to be traced to its
> source or checked for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡 never dogfooded.** Written from craft knowledge of multi-tenant software and the existing blocks of
this repository. No system was built or run while writing it.

## Sources
No external source was read for this block. The review of candidate sources found no permissively licensed
generic document on isolation models: the PostgreSQL documentation on row-level security was not opened (its
licence was not checked) and no vendor architecture guide was used.

## Not verified
1. **Every database statement** (owners and bypass roles under row-level security, per-session settings leaking
   through connection pools, policy cost, catalogue size with many schemas, cross-engine behaviour) is own
   knowledge and was not checked against any manual. Re-read the manual of your engine and version.
2. **The tier model, sizes and counts at which a model stops working** are deliberately not given; they depend on
   the engine and the workload and must be measured.
3. **Legal points** (deletion duties, backups, retention, residency) are method only and not legal advice.

## Related blocks
`laravel-tenant-context-by-default`, `laravel-tenant-replica`, `authorization-models-and-entitlements-pitfalls`,
`field-and-row-permission-ui-api-pitfalls`, `sql-conventions`, `postgres-operations-and-exposed-api-pitfalls`,
`queue-worker-runtime-pitfalls`, `search-index-sync-pitfalls`, `backup-restore-drill-pitfalls`,
`load-and-capacity-testing-pitfalls`, `security-hardening`, `source-freshness`.

## Source and verification pass 2026-10-21
Opened: the Azure Architecture Center pages on storage and data approaches for multitenant solutions, the noisy neighbour antipattern and tenant life cycle (official documentation, facts only, own words; the documentation repository licence file was not read, so nothing is copied). Points checked and confirmed against them are listed at the head of references 01 and 03. A fourth page (updates across tenants) returned 404. The PostgreSQL row-level security, `set_config` and schemas pages could not be fetched (the fetch tool hit a session limit), so every database statement in §2.2.4 (owner bypass, `FORCE`, per-session setting leaking through pools, function cost) stays "re-read before relying"; the Azure page only adds that row-level security needs the user and tenant identity propagated into every query and that many multitenant systems skip it for that complexity.
Tally: 14 points checked, 11 confirmed, 0 corrected, 11 newly sourced as credits, 3 unverified (all of §2.2.4 database behaviour; schema-per-tenant thresholds; per-tenant encryption trade-off).
Independent verification 2026-10-21: 14 checked, 11 matched, 0 corrected, 3 unverified.
