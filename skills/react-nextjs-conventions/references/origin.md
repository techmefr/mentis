# react-nextjs-conventions — origin and source stamps

> Provenance of `skills/react-nextjs-conventions`. Read it when a rule has to be traced back to its source or
> checked for freshness (`skills/source-freshness`), never to apply a rule.

Independent verification 2026-10-21: 16 checked, 12 matched, 2 corrected, 2 unverified (Next docs at canary, React and TanStack docs at main; sections 14 to 16 prioritised)

Ideas taken from: a market React skill catalogue (perf/rendering/waterfall patterns) for the Next.js
rendering rules; a market React/Node catalogue (`redux-toolkit`) for the RTK paragraph; a market shadcn
catalogue for the component-library section; a market React linter (the `oxlint-plugin-react-doctor` package,
a registry of ~780 deterministic rules, `error`-severity subset filtered for relevance outside niche
frameworks) for the effects/security section; a market open source TypeScript project (the
`typescript-review` skill) for the accessibility/bundle-weight items; **an org skill catalogue for this stack
(36 skills: file and component structure, container/presentational split, naming across identifiers, verbs,
booleans, handlers, query and mutation hooks, typing including derived types, string unions, assertions and
schema validation at boundaries, control flow, hooks discipline, immutability, memo discipline, library-owned
state, query-key factories, mutation callback split, atomic store selectors)** — rules extracted,
de-identified and rewritten generically, with everything naming an internal library or project deliberately
left out (rule C). Mechanisms rewritten, no copied text. Stamped 2026-08-06.

Re-checked directly against the public **React Doctor** tool (react.doctor, the linter this block's
effects/security section already traces to) on 2026-08-10: its documented rule set added three genuine gaps
— prop drilling across component layers (§1.6), several `setState` calls for one logical update belonging
in a `useReducer`/derived value, and a hand-rolled `isLoading` boolean where `useTransition` already applies
(§5.12-13) — plus a missing-`alt` check folded into the existing icon-label rule (§10.1). Everything else it
flags (unnecessary derived-state effects, array-index keys, hardcoded secrets, incorrect hook usage) was
already covered here under a different heading.

**Depth pass 2026-09-08 — all ten sections.** Every section stated its rules and stopped there, so this
pass kept each original point verbatim and added, per point, the mechanism and what the reader actually
sees when the rule is broken; new points were written only where a section was *silent* on a failure mode
rather than terse about one. Before → after: §4 control flow 116 → 1,005 words, §9 security 124 → 1,010,
§8 component library 145 → 944, §10 accessibility/bundle 159 → 909, §7 Next.js 193 → 922, §3 typing
210 → 912, §2 naming 275 → 940, §6 server state/stores 284 → 975, §1 components/files 300 → 952, §5
state/effects/hooks 496 → 1,207. The ten sections alone go 2,302 → 9,776 words; with the router, 3,002 → 10,476.

The additions worth naming are the ones the block had no line about at all, not the elaborations. On the
security side: a `NEXT_PUBLIC_` variable is published content, inlined into every user's bundle at build
time and impossible to un-publish (§9.3); everything a Server Component passes to a Client Component is
serialised into the HTML payload, so handing a whole model row down ships every column it has (§9.10, and
§7.9 from the other direction); a hand-written `POST` route handler authenticated only by a cookie has no
origin check, which Server Actions do carry (§9.11); identity is never read from anything the client can
set (§9.8); and a client-side role check hides a control without protecting anything (§9.9). On
correctness: changing which element wraps a subtree unmounts it, so an "optional card" around a form
destroys what the user typed (§4.9), while the same mechanism used deliberately through `key` is the honest
way to reset a form (§4.10); a cleanup runs on every dependency change and not only on unmount, which for
an unstable dependency is a socket that reconnects on every render (§5.15); state seeded from
`localStorage` or `window` renders differently on the server and makes React discard the tree (§5.19); a
query key missing one of its inputs makes two different requests share a cache entry, so changing a filter
shows the previous filter's rows (§6.4); and reading cookies or headers opts a whole route tree out of
static rendering, which makes a shared helper a rendering decision (§7.5).

Two structural notes. `§4.2` is new and resolves a real collision: the guard-first habit of §4.1 and the
rules of hooks (§5.1) disagree about where an early return goes, and neither section had said so. And the
numbering of the three points this block's 2026-08-10 React Doctor re-check had added — §1.6 prop
drilling, §5.12-13 setState-count and `useTransition`, §10.1 missing `alt` — was deliberately preserved,
since the stamp above cites them; all twenty-eight intra-block `§N.M` references were then re-checked one
by one against the current numbering, and four that the renumbering had left pointing at the wrong rule
were corrected (§3.4 → §3.9 for exhaustiveness, §3.6 → §3.15 for boundary validation, §6.2 → §6.3 for the
key factory, §7.8 → §7.13 for the exported Server Action).

Measured against the org catalogue's react plugin (36 skills, 9,302 words), this block is now the first to
cross it: 10,476 words of rules against 9,302, where it stood at x3.1 before the pass. That is a
same-subjects-same-depth statement about this stack only, and it is the cheapest of the remaining stacks to
cross — the react catalogue is the thinnest of the four the operator's plugins carry.

**Widened against the current React/TanStack Query surface, 2026-09-09.** The block already crossed the
org catalogue's react plugin on volume (x0.89) before this pass, so the question was not coverage of that
catalogue — it was whether the block still described the idiom the ecosystem actually uses, checked
against React's own release notes and TanStack Query's v5 docs rather than against a source catalogue:

- **§5.21–§5.23** — `useActionState` for a form submission, replacing a hand-rolled pending boolean around
  a `try`/`catch` (point 12's several-`setState` problem, solved by the framework); `useFormStatus` for a
  submit button that reads pending state without prop-drilling; `useOptimistic` for the update a user
  should see immediately, with the rollback automatic rather than hand-written (point 6 still governs what
  the real state is); and `use()` for reading a promise or context conditionally, where the rules-of-hooks
  restriction in point 1 would otherwise force the read above a pointless check.
- **§5.24** — a project with automatic memoisation enabled changes what point 4 recommends: a manual
  `useMemo`/`useCallback` there is now redundant rather than merely unmeasured, and the point says so
  rather than leaving point 4 to read as contradicted.
- **§6.17** — `useSuspenseQuery` accepts a narrower option set than `useQuery` (no `enabled`, no
  `placeholderData`), because it is a different contract, not a stricter version of the same one; reaching
  for it and then trying to bolt `enabled` back on is the tell.
- **§6.18** — prefetching in a Server Component and reading the same query in a Client Component are two
  separate caches unless the dehydrated cache is passed down and rehydrated, which is the usual reason a
  page fetches everything twice.

Router plus sections: 10,476 → **10,999 words**. Against the org catalogue's react plugin, the ratio moves
from x0.89 to **x0.85** — still the strongest ratio in the depth table, now by a wider margin, and this
pass adds nothing the catalogue's 36 skills already covered: the questions asked were current-platform
questions, the same method used for `csharp` and `design-patterns` the same week.

**Dogfooded, 2026-09-10.** First real dogfood of this block: a small Next.js 16 (App Router, Turbopack) +
React 19 + TypeScript app built from scratch in `/tmp/dogfood-react` (outside this repo), applying the
block's rules directly rather than researching new ones — a TanStack Query hook through a query-key factory
(§6.3), a Zod schema at the API boundary with the type derived from it (§3.15-16), a container/presentational
split (§1.4) with the derived "remaining count" computed via `useMemo` in the container rather than stored
(§5.2), a colocated RTL/Vitest test (§1.11), strict typing with no `any`/`as` anywhere. `tsc --noEmit`,
`eslint .` and `next build` all passed clean on the first try with the rules applied as written; the Vitest
suite passed 2/2 after resolving ordinary fresh-install peer-dependency friction (`vite`, `@testing-library/dom`
not auto-pulled), which is tooling noise rather than a convention gap and isn't reflected in the rules.

One real gap surfaced by the build, not by inspection: §1.3 ("named exports only, never `export default`")
is unconditionally worded, but `app/page.tsx` and `app/layout.tsx` **must** use `export default` — Next's
router loads these file-convention modules by a default-export contract with no named-export form, confirmed
by the build itself rather than assumed. §7.10 already carved out the opposite exception for `route.ts`
(named handlers only) one section over, so the block stated one convention-file exception without stating
its mirror image next to the general rule it qualifies. Fixed by adding the App Router file list as a named
exception to §1.3, with a cross-reference to §7.10, and a matching cross-reference added at §7.10 pointing
back. Every other rule read (§1, §3, §5, §6, §7 in full; §9 skimmed for the fetch boundary) matched what the
build and lint gates actually enforced — no further edits made.

**Testing, boundaries and further security surface, 2026-10-02.** §11, §12 and §13 are new. Idea taken from
the public ECC repository (MIT licence, read 2026-10-02): its React rule files for testing, patterns,
hooks, security and coding style. The comparison matrix called React covered; the re-read found no testing
section here at all, no error-boundary or compound-component guidance, and a short list of security items
(`rel` on new-window links, inline-data escaping, prototype pollution, the content security policy, source
maps, third-party components) that §9 did not state. Mechanisms rewritten in our terms. Differences on
purpose: no per-layer coverage percentages (§11.16), no mandated test runner or interception library name
beyond describing the roles, no shipped skeleton of a helper file, and the hooks guidance already in §5 was
not repeated. The facts come from the React documentation (error boundaries, Suspense, the external-store
hook, refs, portals, keys, forms and the server rendering notes), the testing library's guiding principles
and query-priority page, the OWASP cheat sheets (prototype pollution, CSP, XSS in script contexts) and the
HTML standard's `rel` behaviour for `target`, written from knowledge of them and **not re-fetched on the
day**. The ref-as-prop statement (§12.11) and the server-component test advice (§11.14) depend on the React
and Next.js majors and must be re-read against the ones in use.

**Next.js 16 Cache Components, 2026-10-02.** §14 is new. Primary source: the framework's own documentation
(`vercel/next.js`, `docs/01-app`, MIT licence), read from a shallow clone of the default branch on 2026-10-02
(the latest release on the package registry that day was 16.3.8): the caching and revalidating getting-started
pages, the `cacheComponents` configuration page, the `use cache` directive reference, the `cacheLife` and
`updateTag` references, the migration guide to Cache Components and the version-16 upgrade guide. Mechanisms and
defaults are the framework's, the numbering, grouping, wording and mechanical checks are ours; no text was
copied. The same pages include text addressed to coding agents (an adoption skill and a prompt to give an
agent): it was read as data, summarised as a fact (the migration is driven by validation insights) and not
followed. **Facts that move, with their pin (16.x):** the `default` cache profile values (stale 5 minutes,
revalidate 15 minutes), the built-in profile names, the required second argument of `revalidateTag`, the
`generateStaticParams` non-empty rule, the unsupported `dynamicParams`, the `instant` opt-out and partial
prefetching (marked `[verify]` in §14 until 2026-12-10: both confirmed in a release that day, see the last paragraph). **Not read,
a stated gap:** the instant-navigation, ISR with Cache Components, authentication with Cache Components,
offline-support and prefetching-optimisation guides, the `cacheHandlers` configuration, and the codemods. The
server-action result contract and idempotency idea were not added in that pass: no primary source had been read for them; closed below.

**Server Action result contract and idempotency, 2026-10-02.** §15 is new. Primary source: the framework's own
documentation (`vercel/next.js`, `docs/01-app`, MIT), shallow clone of the default branch, whose package version that
day was 16.4.0-canary.57 while the latest release on the registry was 16.3.8: the Server Actions and Mutations
guide (single-response model, sequential dispatch, security, deployment), the forms guide (validation, pending
states, bound arguments), the error-handling page (expected errors as return values), the data-security guide
(built-in action protections, input validation) and the `use server` directive reference. Mechanisms are the
framework's; the numbering, the result-union rule, the ordering rule and the mechanical checks are ours; no text
was copied. **Idempotency is our rule, derived, not read:** the documentation contains no statement about
duplicate execution (a search of the whole documentation tree for the word found one unrelated cache-tag page).
The rule is built from facts the documentation does state (an action is a POST, a client dispatches in sequence
and the page calls that an implementation detail, identifiers rotate per build and the UI is told to offer a
retry) and from the in-repo block `skills/laravel-post-may-run-twice`, whose database-level reasoning does not
depend on the stack. **Facts that move, with their pin (16.x):** the identifier rotation period of 14 days, the
1 MB default body limit and the configuration key's location (shown under the `experimental` object in the
guide), the `updateTag` and `refresh` semantics, and the sequential dispatch (documented as changeable).
**Not read, stated:** the React documentation for `useActionState` and `useOptimistic` (only the framework's
quotations of them), the `authInterrupts` and tainting references, and rate limiting beyond its mention. Text
addressed to coding agents on neighbouring pages (an agent guide and a prompt block) was read as data and not
followed.

**Gap pass 2026-10-08 against Vercel's public `vercel-labs/agent-skills` (MIT).** Re-read its
`react-best-practices` (8 categories, 40+ rules), `react-view-transitions` and `composition-patterns` against
this block, keyword by keyword. Waterfalls, Suspense, `next/dynamic`, barrel imports, hydration and
accessibility were already here; what was absent became a new §16 (transitions and deferred values, refs for
transient values, derived subscriptions, hoisted defaults and JSX, `content-visibility`, SVG wrapper
animation, explicit conditional rendering, `<Activity>`, passive and shared listeners, versioned storage,
layout thrashing, idle work, intent-based preloading, third-party deferral, resource hints, View
Transitions) and four points at the end of §7 (`React.cache`, `after()`, module-level static I/O, minimal
RSC props). Mechanisms rewritten with the symptom a reader sees, no copied text; the React 19.2 and Next
APIs cited (`Activity`, `after()`, `ViewTransition`) are version-gated: check the project's React and Next versions before applying them. `react-native-skills` was deliberately left out: mobile on this stack is
responsive web, and the layout/touch rules that transfer live in `skills/webperf/references/`.

**Dogfooded, 2026-10-19.** Second real pass, on Next 16.4.2, React 19.3, TypeScript 7.0.2 (`~/dogfood/react`,
outside this repo): a slice with a root layout and a Suspense-wrapped server component fetching with
`Promise.all` (§7.1-2), a dynamic `[id]` page awaiting `params` with `notFound()` (§7.4, §7.7), a GET route
handler with named export (§7.10), a `React.cache` session reader over `cookies()` with `server-only` modules
(§7.5, §7.18-19), a client form using `useActionState` against a Server Action returning a shared result union,
validating first and ordering invalidate then `redirect` (§15.1-6), strict `tsc --noEmit` (with
`noUncheckedIndexedAccess`) and `next build`, first without then with `cacheComponents`. ESLint was not run:
typescript-eslint is not installed, so no config could parse the files. `tsc` and the first build were clean once
the demo's own `"type": "commonjs"` was fixed (tooling noise). With the flag on, the build rejected the `[id]`
page for awaiting `params` outside a boundary, exactly what §14.3 and §14.12 predict; fixed by a Suspense wrapper.
Two real gaps, both added to §14 (rules 21-22): the missing `partialPrefetching` option, which the build warns
about, and a GET route handler that becomes static when its awaited data resolves instantly. `instant = false`,
marked `[verify]` before, was accepted by 16.4.2. Not exercised: `use cache`, `cacheLife`, tags, tests, an
idempotency key.

**Re-check pass, 2026-10-20 (sourcing).** Shallow clones read, each LICENSE file read first: reactjs/react.dev (CC BY 4.0,
LICENSE-DOCS.md), testing-library/testing-library-docs (MIT, copyright 2019 Alex Krolick), TanStack/query (MIT, copyright
2021-present Tanner Linsley); Next.js was read earlier (MIT). Confirmed and credited, rewritten in our own words:
- §11.2, §11.3, §11.6: Testing Library query priority and `findBy`/`queryBy`, user-event sessions, TanStack testing guide.
- §12.2, §12.4, §12.11, §12.12: React reference pages on error boundaries, `useSyncExternalStore`, `forwardRef` (ref as a prop
  in React 19) and `createPortal`.
- §6.17: TanStack suspense guide (no conditional enabling, no `placeholderData`).
The earlier line "written from knowledge and not re-fetched" is therefore now false for those points only; it still
holds for the rest of §11 to §13. **Searched, not opened because of licence:** the OWASP cheat sheets (CC BY-SA) and the
MDN pages (CC BY-SA) behind §13; **no permissive source found, searched:** react.dev for CSP, prototype pollution and
`rel` on new-window links (not covered by those docs). **Still unsourced:** §11.5, §11.9 to §11.16, §12.1, §12.3,
§12.5 to §12.10, §12.13 to §12.15, §13 in full, §1 to §10 (market catalogues and the org catalogue, none re-opened), §16
(read on 2026-10-08, not re-read), and the version-gated React 19.2 and Next APIs. The `vercel-labs/agent-skills` clone
attempted in this pass failed, so §16 was not re-checked. Nothing was found to correct or delete.

**Source pass 2026-10-20.** Closes part of the "written from knowledge, not re-fetched" gap of the 2026-10-02
testing, boundaries and security pass, and checks the 2026-09-09 React 19 and TanStack Query points. Read, as
facts rewritten in our words, nothing copied:

| Source | Licence (file read 2026-10-20) | Used for |
|---|---|---|
| React documentation (`reactjs/react.dev`): `Component` (error boundaries), `useSyncExternalStore`, `createPortal`, `useOptimistic`, `use`, the React 19 release post | CC BY 4.0 (`LICENSE-DOCS.md`, title line read) | §12.2, 12.4, 12.11, 12.12, §5.21-23 |
| TanStack Query docs (`TanStack/query`, `docs/framework/react/guides`: suspense, advanced SSR) | MIT (`LICENSE` read) | §6.17, 6.18 |
| Testing Library docs (`testing-library/testing-library-docs`: queries, guiding principles, user-event intro) | MIT (`LICENSE` read) | §11.1-3 |
| Next.js documentation (`vercel/next.js`, `docs/01-app`: content security policy, `poweredByHeader`, `productionBrowserSourceMaps`) | MIT, as for the §14 pass | §13.4, 13.7 |
| HTML standard (WHATWG), the `noopener` and `noreferrer` link types | read for facts only | §13.1 |

Not opened on purpose: the OWASP cheat sheets (CC BY-SA 4.0) and MDN (CC BY-SA); their facts stay as written.
The `useFormStatus` reference page returned 404; its behaviour is confirmed only through the React 19 post.

**Confirmed** (credit added, marker dropped for that point): §12.4 external-store hook for consistent reads and a
server snapshot; §12.11 ref as a prop on 19; §12.12 portal events follow the React tree and focus is the
component's job; §5.21 action state and pending flag; §5.22 automatic revert; §5.23 conditional `use`;
§6.17 no `enabled` or `placeholderData` on the suspense hook; §11.1-3 query priority and awaited user-event
(user-event setup before render is now stated); §13.1 `target="_blank"`; §13.7 `X-Powered-By` and production
source maps.
**Corrected:** §12.2 said boundaries miss all asynchronous code; the documented exception is an error thrown in a
transition function (now stated). §13.1 said "current browsers"; the source is the HTML standard (default
`noopener`, `noreferrer` implies it). §13.7 said source maps are "not served publicly unless the project decides":
Next serves them publicly when enabled and they are off by default (reworded). §11.2 query order lacked display
value and title (added).
**Added** (concrete pitfalls, from the pages above): snapshot-caching loop and stable subscribe (§12.4);
`useOptimistic` outside a transition (§5.22); promise created in render with `use`, and a rejection not caught by
`try`/`catch` (§5.23); suspense-query error and waterfall behaviour (§6.17); per-request client, stale time above
zero and Server Action as query function (§6.18); nonce needs dynamic rendering (§13.4).
**Deleted:** nothing.

**Still unsourced after this pass:** §13.2 (script-context escaping), §13.3 (prototype pollution), §13.4
report-only rollout (the Next page does not mention it), §13.5-6, §13.8-10, §11.4-16 beyond the three read
principles, §12.1, 12.3, 12.5-10, 12.13-15, §1-4 and §8, §10 (written from the org catalogue and craft
knowledge), and the idempotency rule of §15 (derived, as stated above). The React `useActionState` and
`useFormStatus` reference pages were not read directly. A permissive prose source for component-composition
guidance was not found beyond the Vercel repository already credited (searched: react.dev, TanStack docs,
Testing Library docs).

**Composition pass, 2026-11-16.** §12.16 and §12.17 added. Idea taken from the composition rules of the Vercel agent-skills repository (`composition-patterns`: a context interface of state, actions and meta that any provider implements; lifting state into a provider so siblings outside the frame can read it), read in its generated AGENTS.md on 2026-11-16; the file states no licence and the repository's licence file was not read, so the credit is to the idea only and the wording is ours. Already held before this pass and not repeated: boolean-prop sprawl and explicit variants (§8.8), compound components (§12.6), children over render props (§12.5), ref as a prop (§12.11). Not taken: the `use()` replacement for `useContext`, which §12 does not need to rule on.

**Re-checked on 2026-12-10, 16.3.8 to 16.5.1** (the 16.4 and 16.5 release posts, the v16.4.0 and v16.5.0 notes, and
the documentation pages for `instant`, `partialPrefetching`, `revalidateTag` and the remote cache directive): no rule
became wrong. The two `[verify]` markers of §14 are resolved: the `instant` segment export is stable from 16.3.0 and
`partialPrefetching` was introduced in 16.3.0. Completed in §14: the cache key and cross-deployment persistence of
the remote variant under Turbopack (rules 6 and 8, from 16.5), tag case-sensitivity (rule 19), `navigation()`,
`prefetch()` and the `navigation` link value (rule 20). Seen and not turned into rules: the `ensureStatic` segment
export (16.4), and Cache Components enabled by default in new projects from 16.4. Not read: the patch notes from
16.3.9 to 16.4.6 and 16.5.1; the 128-tag limit and the limits of §15 were not re-read. The documentation now
prefers `io()` to `connection()` with Cache Components (rules 7 and 16 still name `connection()`); since when is
unknown, so the rules were left as they are.
