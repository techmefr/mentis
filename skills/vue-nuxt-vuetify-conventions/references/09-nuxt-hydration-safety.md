# vue-nuxt-vuetify-conventions §9 — Nuxt: hydration safety and the choice of data primitive

> Section 9 of `skills/vue-nuxt-vuetify-conventions`. Read it when SSR, `useFetch`/`useAsyncData`, or a value that only exists client-side. The other sections and the guardrails stay in `SKILL.md`.

## Contents

- 1. Never
- 4. `useAsyncData`/`useFetch` should get an explicit string key by default, not only inside a loop
- 5. Nuxt 4: `useAsyncData`/`useFetch`'s returned `data` is a `shallowRef`, not a deep `ref`
- 9. "It looks fine" is not evidence of hydration safety
- 10. `<ClientOnly>` is a hole in the server render, not a free escape hatch
- 11. Everything a server-side fetch returns is serialised into the HTML payload
- 12. `useFetch` runs on the server and again on the client unless the payload is reused
- 13. A server-side call to your own API is anonymous unless the request context is forwarded
- 14. The server has no browser locale or timezone
- 15. Checklist before merging a page/component
- 17. A shared `useFetch` factory is the fix for options repeated at every call site, not a new primitive
- 19. `useNuxtApp().payload` is the same object the checklist in point 15 is really about
- 26. Awaiting a lazy fetch does not wait for it on a client navigation


1. **Never** `Date.now()`, `Math.random()`, or any direct `window`/`document`/`navigator`/`localStorage`
   access at the level of the synchronous `setup()`: those globals don't exist server-side, and a
   non-deterministic value diverges between the two renders (hydration mismatch). Isolate it in
   `onMounted`, behind `import.meta.client`, or in `<ClientOnly>`.
2. The same rule inside a `computed` getter: a `computed` is evaluated server-side too.
3. Choice of data primitive according to the need:
   - `useFetch`: a simple call tied to the component's lifecycle, automatic cache/dedup.
   - `useAsyncData`: transformation/aggregation before returning, or several sources combined.
   - `$fetch`: an imperative call outside the render cycle (form submit, user action).
   - `useState`: SSR-safe shared state between components (not a classic global `ref`).
   - `useCookie`: state that has to survive a reload and be readable server-side.
   - `useRequestFetch`: a server call that has to forward the incoming request's headers/cookies.
4. **`useAsyncData`/`useFetch` should get an explicit string key by default, not only inside a loop.** The
   auto-derived key is built from the file path and line number: fine for a single static call, but it
   collides or drifts as soon as the call site isn't singular — inside a loop (the classic case, always a
   unique key per iteration), inside a dynamic/conditionally-rendered component, or after a refactor that
   moves the line. An explicit key is the cheap default; relying on the auto-derived one is the exception
   to justify, not the other way round.
5. **Nuxt 4: `useAsyncData`/`useFetch`'s returned `data` is a `shallowRef`, not a deep `ref`.** Mutating a
   nested property (`data.value.items.push(x)`, `data.value.user.name = x`) no longer triggers a
   re-render — only replacing the whole object does. Code that mutated the fetched object in place under
   Nuxt 3 goes silently stale under Nuxt 4; replace the object with a fresh spread, or reach for
   `useState`/a store when nested mutation is genuinely needed. [Nuxt 4 upgrade guide,
   nuxt.com/docs/4.x/getting-started/upgrade, read 2026-08-10.]
6. `routeRules` (`nuxt.config`) to arbitrate rendering per route (`ssr: false`, `prerender`, `swr`, cache)
   rather than conditionals in every page.
7. Lazy hydration (`<Lazy...>`, `hydrate-on-visible`/`hydrate-on-interaction`) for any heavy component
   outside the initial viewport.
8. **Client-side error handling has its own toolkit, distinct from the server-side `createError()` in
   §11.10**: `error.vue` at the app root replaces the page for a fatal/unhandled error;
   `NuxtErrorBoundary` wraps a section of the tree so one widget failing doesn't take down the whole page
   (a dashboard with independent cards is the textbook case; from 4.7 it also catches during server rendering
   under the experimental `ssrErrorBoundary` option, and its error slot has its own `clearBoundaryError`, which
   the global `clearError` does not replace); `useError()` reads the current global error
   reactively; `showError()`/`clearError()` set/clear it programmatically; `onErrorCaptured` (component
   tree) and the `vue:error` hook (anything that reaches the top) are the two places to intercept before
   Nuxt's default handling takes over. A `useFetch`/`useAsyncData` call that never reads its `error`
   return value is swallowing a real failure state silently rather than handling it.
   [nuxt.com/docs/getting-started/error-handling, read 2026-08-10.]
9. **"It looks fine" is not evidence of hydration safety.** Vue reconciles some divergences without
   telling the user, and the ones it cannot reconcile it patches at a cost, so a mismatch routinely ships
   looking correct and surfaces later as a wrong attribute, a lost event listener or a flicker on one
   browser. The dev-mode warning is the actual signal — read the console on the page you changed rather
   than concluding from the screenshot.
10. **`<ClientOnly>` is a hole in the server render, not a free escape hatch.** The subtree is absent from
    the HTML, so the user gets a gap and then a pop-in, and any content inside it is invisible to a
    crawler. Give it a `fallback` sized like the real thing, and wrap the smallest possible part — a whole
    page inside `<ClientOnly>` is a single-page app with an SSR bill attached.
11. **Everything a server-side fetch returns is serialised into the HTML payload.** The `data` a page
    fetched during SSR is embedded in the page source, so a query that selects more than the template
    renders ships those fields to the browser in plain sight — including the ones authorisation was
    supposed to keep out — and inflates the document for every visitor. Select what the screen needs, on
    the server side.
12. **`useFetch` runs on the server and again on the client unless the payload is reused.** The dedup and
    the key are what make it one request (point 4); a hand-rolled guard around a fetch is the usual sign
    that the primitive is being fought rather than configured, and it trades a double request for a page
    that renders empty on the server.
13. **A server-side call to your own API is anonymous unless the request context is forwarded.** Cookies
    and headers do not travel automatically, so the same endpoint answers 200 in the browser and 401
    during SSR — which reads as a flaky backend. That is what `useRequestFetch` is for (point 3), and the
    choice is worth stating explicitly at the call site.
14. **The server has no browser locale or timezone.** A date or number formatted during SSR uses the
    server's settings, so it renders one way in the HTML and another after hydration — visibly, on the
    first paint. Decide whose timezone the value is in (§6.10) and format on the side that knows it.
15. **Checklist before merging a page/component**: no non-deterministic value outside a client hook; the
    fetch primitive matches the need; an explicit key on every `useFetch`/`useAsyncData`; no nested
    mutation relied on for reactivity on a Nuxt 4 fetch result; no data leaking between requests through
    module-level state; nothing in the SSR payload the template does not render; `routeRules` set if the
    page needs a non-default rendering mode; a fetch's `error` state read and handled, not just its
    `data`; and the dev console clean of hydration warnings on the page you touched.
16. **Two calls sharing a key share one `data`/`error`/`status`, so the second call's options do not apply
    to the first's in-flight request.** Point 4's explicit key stops the collision the auto-derived key
    causes by accident; the same sharing now happens on purpose when two components genuinely want the same
    resource, and the trap is assuming a `transform` or `default` passed at the second call site somehow
    reruns for a fetch the first call already resolved — it does not, because there is one shared entry, not
    two independent requests that happen to agree on a name.
17. **A shared `useFetch` factory is the fix for options repeated at every call site, not a new primitive.**
    Wrapping `useFetch` with the project's base URL, error handling and auth header once and exporting the
    wrapped function keeps point 8's error-handling and point 13's context-forwarding rules in one place
    instead of copy-pasted into every page that fetches — a call site that reaches for raw `useFetch` next
    to a codebase that already has the wrapped version is the tell one of the two paths is unreviewed.
18. **`callOnce` is for a side effect that must run exactly once across both renders, not for a value the
    template needs back.** Registering an app-init side effect (a store seed, an analytics call) in a plain
    `setup()` runs it once server-side and again client-side on hydration; `callOnce` writes its own marker
    into the payload so the client-side run is skipped. It takes a key the same way `useFetch` does (point
    4) — an unkeyed call at a non-unique call site collides the same way. [nuxt.com/docs/4.x/api/utils/call-once,
    read 2026-09-10.]
19. **`useNuxtApp().payload` is the same object the checklist in point 15 is really about** — everything
    `useState`, a keyed `useAsyncData`/`useFetch`, or `callOnce` writes lands there and is what gets
    serialised into the HTML. Reading it directly is a debugging tool (what actually shipped to the
    browser, versus what the code intended to fetch) rather than a call site's normal way to get data — a
    component reaching into the payload by key instead of calling the composable that owns it is bypassing
    the cache/dedup the composable provides. [nuxt.com/docs/4.x/api/composables/use-nuxt-app, read
    2026-09-10.]
20. **`definePageMeta({ ssr: false })` opts one page out of server rendering; it is not the same decision as
    wrapping a fragment in `<ClientOnly>` (point 10).** The whole page ships as a client-rendered shell, so
    every hydration-mismatch rule above stops applying to it *and* every SEO/first-paint cost of client-only
    rendering applies to the whole route, not just a widget — reach for it when the page depends on
    something genuinely unavailable server-side (a browser-only SDK, a device API), not as a shortcut past a
    mismatch that a narrower `<ClientOnly>` or a mounted-guard would fix locally.
21. **Nuxt DevTools' payload/state panels (from 4.7 a separate dev dependency, `@nuxt/devtools`, no longer
    installed with Nuxt) show what actually serialised, which is the fastest way to check
    point 11 and point 15 without grepping the HTML by hand.** A field the template never binds but that
    still shows up in the payload panel is the over-selection point 11 warns about, caught before a review
    rather than after a security report.
22. **Testing a data-fetching component under a unit runner (Vitest + `@nuxt/test-utils` or a mocked
    `#app` runtime) exercises only the client-side branch of `useFetch`/`useAsyncData` unless the SSR
    utilities are explicitly invoked** — a suite that never renders the server path can pass green while a
    real SSR request 401s (point 13) or leaks a field (point 11), because the divergence this whole section
    is about only exists between two render paths a client-only test never runs both of.
23. **`AbortSignal.timeout()` composed with a request's own cancellation signal (`AbortSignal.any([...])`) is
    the client-side half of the timeout story; the server side of it is a separate concern this section
    doesn't own.** A `$fetch` call with no timeout at all hangs the UI's loading state for as long as the
    network allows, which on a flaky connection is indistinguishable from the app being frozen — pairing a
    sane timeout with the abort-on-navigate pattern (§13.13) keeps a stale in-flight request from resolving
    into a page the user already left. [developer.mozilla.org/en-US/docs/Web/API/AbortSignal, read
    2026-09-10.]
24. **A hydration mismatch caused by browser extensions (an injected attribute, a wrapped `<body>`) is not a
    bug in this codebase's code, and chasing it as one wastes a review.** The dev-mode warning point 9 says
    to trust still fires for it; the tell is that the mismatch is on an attribute the app never sets and
    disappears in a clean profile — worth a quick check before assuming the fetched data or the primitive
    choice is at fault.
25. **Gate a fetch that depends on something not yet known with `enabled`, not with `immediate: false` and a
    hand-written guard (Nuxt 4.5 and later).** `enabled` takes a boolean, a ref or a getter. While it is false
    every execution is blocked: the first fetch, `execute`/`refresh`, and watcher-triggered refetches. Turning
    it from true to false cancels a request in flight without clearing `data`, and turning it back on does not
    refetch by itself, so call `refresh` or `execute` when the gate opens if the data is due. `immediate:
    false` only skips the first call: a watcher or a stray `refresh` still fires, which is how a request for
    "no id yet" reaches the server. Use `enabled` for a selected id, a signed-in user, a feature switch or a
    prerequisite query; use `immediate: false` for "wait for the user to click", which is what `execute` and
    the `idle` status are for. Pass the handler's abort signal on to the request, as the documentation's
    examples do, so that a cancellation can abort the underlying request. Calls that share a key may
    differ in `enabled`, but they still share one `data` (point 16). The `serialize` and `middleware` options
    are stable from 4.6: check the installed version before using them on an older line.
26. **Awaiting a lazy fetch does not wait for it on a client navigation.** `await useLazyFetch(...)` or
    `await useFetch(..., { lazy: true })` still blocks the server render, but on the client the await resolves
    at once with `data` at its default, so the template must handle `status` (idle, pending, success, error).
    If the navigation should wait for the data, drop `lazy`; do not rely on the await. Also: the handler must
    return a defined value, because a handler returning nothing can make the request run again on the client,
    and it should be free of side effects (use `callOnce` for a one-time effect, point 18).
