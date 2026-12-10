# dora-ict-risk-and-incident-pitfalls: origin and source stamps

> Provenance of `skills/dora-ict-risk-and-incident-pitfalls`. Read it when a rule has to be traced to its
> source or checked for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡 never dogfooded.** Written from a regulation text, never run by us: no entity, register or incident
was handled. This block is a working method, not legal advice, and it does not replace counsel or the
entity's compliance function.

## Sources (all read 2026-10-19, restated in our own words, no text copied)

| Source | Licence | What it gave |
|---|---|---|
| Regulation (EU) 2022/2554, https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32022R2554 : Articles 2, 3 (definitions used), 4, 5, 6, 7 to 14, 15 and 16 (delegations and simplified regime), 17 to 20, 23, 28, 29, 30 | Official text of the European Union, reused with mention of the source | Scope list and exclusions, proportionality, governance, inventory, protection, detection, continuity and backup, learning, incident process, classification criteria, reporting stages, client information, register of information, pre-contract checks, concentration, contract provisions, exit |

The text was read in a real browser (EUR-Lex answers an empty HTTP 202 to curl and to the fetch tool) and is the
version published in the Official Journal of 27.12.2022, not a consolidated or corrected one. Method for
retrieving official text: `business/regulatory-watch` §5.

## Removed
1. **Every deadline and threshold.** The regulation's application date, the incident reporting time limits,
   materiality thresholds and register templates are set elsewhere or were not used as rules; none is stated.
2. **Chapter IV (resilience testing) and Chapter V (oversight of critical providers, information sharing).**
   Articles 24 to 27 and 31 onward were not read, apart from cross-references seen in the articles above.
3. **Articles 7, 15, 16(3) detail and 21, 22.** Seen, not turned into rules.
4. **Technical standards and delegated acts** under Articles 15, 18, 20, 28 and 30. Not read.

## Not verified
1. **Amending acts**: the EUR-Lex document page of the Regulation, checked on 2026-12-10, lists corrigenda and
   no amending act (https://eur-lex.europa.eu/legal-content/EN/ALL/?uri=CELEX:32022R2554), so the articles read
   are unamended. The corrigenda and the consolidated version were not opened; the block still tells the reader to
   read the current text.
2. **Technical standards** (incident classification and thresholds, reporting content, time limits and
   templates, register templates, subcontracting content) and national transposition or supervisory practice.
   EUR-Lex lists the supplementing acts by number, which is where to start reading: Regulations (EU) 2024/1502,
   2024/1505, 2024/1772, 2024/1773, 2024/1774, 2025/295, 2025/301, 2025/420, 2025/532 and 2025/1190 (list read
   2026-12-10, none opened).
3. **Whether any given entity or supplier is in scope**, or critical, and which category applies.
4. **Own guidance, flagged in the text:** the two-field incident record, dummy-incident route tests, the
   register row design, the clause checklist with locations, the audit evidence pack, the exit data export test.
5. **Cross-references to other blocks** are by name; section numbers are cited only where they exist.

## Related blocks
`business/fintech-compliance`, `business/vendor-management`, `business/regulatory-watch`,
`skills/source-freshness`.
