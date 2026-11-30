# dotnet-msbuild-and-nuget-publish-pitfalls: origin and source stamps

> Provenance of `skills/dotnet-msbuild-and-nuget-publish-pitfalls`. Read it when a rule has to be traced to its
> source or checked for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡.** Written from reading, never run by us. Nothing was built, packed or published while writing it.
Overlaps with `skills/dotnet-conventions` (2026-10-19); cross-referenced, not merged.

## Sources (all read 2026-10-16, rewritten in our own words, no text copied)

| Source | Licence | What it gave |
|---|---|---|
| dotnet/skills (commit 6364668): `msbuild-antipatterns` skill and its references (entries 01 to 23, PrivateAssets list, quick-reference checklist) | MIT (LICENSE re-read) | Part 1 and part 2 rules |
| dotnet/skills: `dotnet-aot-compat` skill (critical rules and checklist) | MIT | IL warning rules |
| dotnet/skills: `nuget-trusted-publishing` skill and `publish-workflow.md` template | MIT | Trusted publishing rules and troubleshooting |
| dotnet/skills: `convert-to-cpm` skill (description and mode section only) | MIT | Only the fact that Central Package Management is the fix for version drift |

## Removed in the verification pass (no page supporting them)
- Pinning the SDK with `global.json` and a roll-forward policy, committing lock files, `.slnx` for new
  solutions, keeping the NuGet audit on, deterministic CI builds and flagging `NoWarn` or
  `TreatWarningsAsErrors=false` as slop: the review attributed them to a hygiene repository that could not be
  cloned (not found) and to files of the dotnet/skills repository that were not read for these rules. Not
  written.
- "Suppressions at the narrowest scope with a written justification": not found in the files read; the one
  suppression rule read is the IL one, which says never.
- The API shape extras (exception handler logging, no Swashbuckle, validation on a later release, enums as
  strings): not in the files read for this block.

## Not verified
1. **Own guidance, flagged as such in the text:** the evaluation-based check for a duplicate instance (part 2),
   the review ordering (part 1).
2. **The catalogue is one team's guidance**, written for agent use; facts about MSBuild behaviour (instance
   identity, evaluation order, path normalisation) were not re-checked against the MSBuild documentation.
3. **The Central Package Management conversion procedure** was not read beyond its description.
4. **The skill that compares evaluations for a clash** was not read.
5. **The nuget.org policy fields and the one-hour and seven-day figures** are the skill's statements, not checked
   against the nuget.org documentation page it links.
6. **Trusted publishing for hosts other than GitHub Actions** is not covered by the source.
7. **The AOT skill's procedure beyond the critical rules** (polyfills, per-feature recipes) was not read.

## Related blocks
`dotnet-conventions`, `ci-workflow-hardening`, `dotnet-testcontainers-and-time-seam-pitfalls`.

## Source and verification pass 2026-10-21
Source and verification pass 2026-10-21: 34 points checked, 28 confirmed, 4 corrected, 3 newly sourced, 2 unverified.
Re-read: dotnet/skills (MIT) msbuild-antipatterns, aot-compat and nuget-trusted-publishing skills with the
publish workflow template; Microsoft Learn (CC-BY-4.0) pages on MSBuild conditions, property functions,
Directory.Build.props, incremental builds, ProjectReference metadata, the MSBuild task, Central Package
Management, PackageReference, nuget.org trusted publishing, trimming warnings and `dotnet nuget push`; GitHub
documentation on re-running workflows. Corrections: unquoted-condition rule softened (quotes are required only
for empty values); IL suppression "never" labelled the skill's strict stance against the official guidance;
seven-day policy window (inactive after it, restartable); trusted publishing also documented for GitLab.
Newly sourced: one-hour key lifetime, `--skip-duplicate`, same-commit replay on re-run. Unverified:
`UndefineProperties` on a project reference, and the release-conflict advice for re-runs.
Independent verification 2026-10-21: 34 checked, 28 matched, 4 corrected, 2 unverified
