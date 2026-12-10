---
name: solid-conventions
description: "Use when writing or reviewing SolidJS components: the component function runs once, props and signals are read inside tracking scopes, why destructuring props breaks reactivity, split effects versus memos, control-flow components in place of ternaries and map, stores for nested state, event delegation and cleanup."
paths: "**/*.tsx, **/*.jsx"
---

# solid-conventions

Step 6 of the pipeline (`WORKFLOW.md`), for the signal-based UI library whose JSX looks like React's but whose
runtime does not re-render components. **Status: a base to confront with real work**, no in-house project behind it
yet (same status as `go-conventions`). **Pinned to Solid 2.x** (migration guide of the library's repository read
2026-12-10; latest release on the package registry that day: solid-js 2.0.5, with 1.9.20 kept under the
`v1-latest` tag). Solid 2 renamed or removed a large share of the 1.x API: read `package.json` first, and on a
1.x project use the 1.x names listed in step 6 and none of the 2.x behaviour. The full-stack meta-framework
(SolidStart) and the router are not covered. Habits carried over from React are the main source of defects here,
so each rule says what to unlearn.

## When
As soon as a `.tsx`/`.jsx` file importing `solid-js` is written or modified, during `code` (6) and `review` (8).

## Steps

### 1. The execution model
1. **A component function runs once**, when it is first rendered into the DOM. It is set-up code, not a render
   function. What changes later is carried by signals, memos and stores that the returned JSX reads; nothing
   re-executes the body. Conditions and computations that depend on reactive values therefore go inside the JSX or
   inside a derived function, never in the top level of the body.
2. **Reactivity exists only inside a tracking scope**: the JSX returned by a component, the compute half of an
   effect, a memo. A signal read in the component body, outside any of these, is read once and never updates
   anything; in development Solid 2 warns about such a top-level reactive read. A deliberate one-time read goes
   through `untrack`.
3. **A signal is a getter function plus a setter**: read with a call (`count()`), written with the setter, which
   also accepts an updater from the previous value. Storing an object or array in a signal and mutating it in place
   notifies nobody: set a new object or array, or use a store for frequent nested updates.
4. **A write is not visible to the next read.** Updates are batched in a microtask: after `setCount(1)`, `count()`
   still returns the old value until the batch flushes. `flush()` forces it, and belongs in tests and rare
   imperative code, not in components. There is no `batch` any more.

### 2. Props
1. **Do not destructure props, and do not copy a prop into a local constant**: `const { name } = props` and
   `const name = props.name` both read once and freeze the value (and trigger the development warning of 1.2).
   Read `props.name` where it is used, or wrap it in a function (`const name = () => props.name`) and call that.
2. **Defaults and splitting keep reactivity only through the library's helpers**: merge defaults with `merge`,
   where a key set to `undefined` in a later object overrides the earlier value instead of being skipped; take
   props out with `omit(props, "class", "style")`, which returns the rest (for example to forward it to a DOM
   element) while the named ones are still read from `props`.
3. **Props are read-only**; data flows down, and a child changes the parent's state through a callback prop.

### 3. Derived values, effects, cleanup
1. **Derive with a function; memoise with `createMemo`.** A derived signal (`const double = () => count() * 2`)
   stores nothing and is recomputed by each reader; a memo caches its result and recomputes once per dependency
   change. Memoise expensive or widely read computations. `createMemo` takes no initial value: its second argument
   is an options object.
2. **An effect has two halves: `createEffect(compute, apply)`.** The compute function reads reactive values and
   returns one; only what it reads is tracked. The apply function receives that value and does the side effect
   (DOM work the framework does not do, logging, subscriptions, requests); nothing read there is a dependency.
   The single-function form of 1.x does not exist.
3. **Do not write to a signal to derive a value: use a memo.** Writing inside an owned scope (a memo, a component
   body) throws in development.
4. **Cleanup is the function the apply half returns**, not an `onCleanup` call inside the effect: return the
   function that clears the timer, the listener or the subscription.
5. **`onSettled` replaces `onMount`**: it runs once after set-up, tracks nothing, and may return a cleanup.
   Primitives cannot be created inside it.

### 4. Rendering
1. **Use the control-flow components instead of JavaScript branching in JSX** (this preference is the block's: the
   official pages present these components and neither recommend against a ternary nor against `.map`). `<Show when
   fallback>` for a condition, `<Switch>`/`<Match>` for several, and `<For each>` for every list: by default it is
   keyed, gives the raw item and an index accessor (`index()`), and moves DOM nodes when the order changes; with
   `keyed={false}` the item is the accessor and the index a plain number, for a list whose order and length are
   stable while its content changes. `Index` is gone. Write `keyed` as a literal, since a dynamic boolean makes the
   callback shape ambiguous.
2. **A component chosen at run time comes from the `dynamic(source)` factory** of `@solidjs/web`, hoisted to the
   component body and used like any component. `<Dynamic component>` still works and is deprecated.
3. **`Errored` is the error boundary** (it was `ErrorBoundary`): it catches errors during rendering and updating of
   its children, not errors in event handlers or timers. Its fallback receives the error as an accessor (`err()`)
   and a `reset` function to offer.
4. **Events are camelCase only**: `onClick`, `onPointerDown`. A lowercase `onclick={fn}` now sets an attribute and
   binds nothing (development warning). Delegated listeners are installed on the render root, not on the document.
   The `on:` form is a compile error on a native element: for a native listener or its options, pass a ref
   callback that calls `addEventListener`. An event handler is not reactive: changing the signal that holds a
   handler does not rebind it; call a reactive source inside a stable handler instead.
5. **Styling**: `class` takes a string, an object or an array mixing both (`class={["card", { active: isActive()
   }]}`); `classList` is a compile error. Prefer classes to inline styles.
6. **A ref callback is unowned**: `onCleanup` registered inside one does nothing. Keep lifecycle work in
   `onSettled`.

### 5. Shared state
1. **Context for state tied to a subtree; props for one or two layers.** The context object is itself the provider
   (`<Theme value="dark">`), and `useContext` on a context created without a default throws when no provider is
   above. Do not drill props through several layers that do not use them, and consider restructuring the tree
   first. Module scope is for constants: a signal created there is owned by nothing (own guidance on the
   preference, from the ownership note of the library's design documents).
2. **A store (`createStore`, imported from `solid-js`) is for nested objects and arrays**: it tracks each property
   separately through a proxy, so only what changed updates. Read store values directly (no call) but only inside
   a tracking scope. Write through the setter, which receives a draft to mutate (`setStore(s => { s.user.city =
   "Paris" })`); the path-argument setter and `produce` are gone. `snapshot(store)` gives the plain value.

### 6. On a 1.x project
The names differ and the behaviour of 1.4, 3.2 to 3.5 and 4.4 does not apply. The 1.x equivalents: `mergeProps`
and `splitProps` for `merge` and `omit`; a single-function `createEffect` with `onCleanup` inside; `onMount`;
`Index` beside `For`; `ErrorBoundary`; `classList`; `on:` for native listeners; `createStore` from
`solid-js/store` with path setters; `unwrap`; `batch`; `solid-js/web` for the DOM entry. Upgrading is a migration
to plan (`skills/deprecation-migration`), not a rename pass.

## Output / checkpoint
Components that keep every reactive read inside a tracking scope, with no destructured props, split effects whose
cleanup is returned, and control flow done with the library's components. No dedicated checkpoint: `gate` (7) and
`review` (8).

## Guardrails
No comments in the code produced. Never an install: name the package, the person runs `pnpm add <package>`
(`CONVENTIONS.md`). Never destructure props. Never read a signal in a component body and expect it to update.
Never read a value straight after setting it and expect the new one. A rule with a number or an API name is the
pinned major's; read `package.json` before applying it to another.

## Mechanical checks

Run these from the project root (grep is installed on any POSIX shell; where absent, search the same patterns with the editor). A hit is a candidate to read in context, not a verdict.

```
grep -rnE "const \{[^}]+\} *= *props" src
grep -rnE "const [a-zA-Z]+ *= *props\.[a-zA-Z]+" src
grep -rnE "function [A-Z][A-Za-z]*\(\{" src
grep -rnE "\.map\(" src --include=*.tsx
grep -rnE "\?[^:]+:" src --include=*.tsx | grep -E "return|=>"
grep -rnE "if \(.*\(\)" src --include=*.tsx
grep -rnE "mergeProps|splitProps|onMount|<Index|ErrorBoundary|classList|solid-js/(web|store)| on:[a-z]|\bbatch\(|unwrap\(" src
grep -rnE " on[a-z]+=\{" src --include=*.tsx
```

- A destructured parameter on a component (`function Card({ title })`) is the same defect as rule 2.1.
- `.map(` in JSX is a candidate for `<For>`; a ternary returning JSX is a candidate for `<Show>`.
- A signal call inside an `if` at the top of a component body is rule 1.2.
- The seventh pattern lists 1.x names on a 2.x project (step 6); the eighth a lowercase handler (rule 4.4).

## Origin
First written 2026-10-02 from the official SolidJS documentation and pinned to Solid 1.x. **Re-pinned to Solid 2.x on
2026-12-10**, after the package registry showed 2.0.0 published on 2026-11-17 and 2.0.5 as `latest`. Source of the
2.x facts: `documentation/solid-2.0/MIGRATION.md` in the `solidjs/solid` repository (MIT, licence file read on
2026-10-20), read in full on 2026-12-10; the design documents of the same folder on reactivity, ownership, control
flow, stores and the DOM were searched, not read in full. Mechanisms only, every sentence in our own wording. From
that guide: microtask batching and `flush` (1.4), the development warnings (1.2, 3.3), `merge` and `omit` with the
`undefined` behaviour (2.2), the options argument of `createMemo` (3.1), split effects and returned cleanup (3.2,
3.4), `onSettled` (3.5), `For` keying modes and the removal of `Index` (4.1), the `dynamic` factory (4.2),
`Errored` (4.3), camelCase events, root delegation and the removal of `on:` (4.4), `class` forms (4.5), unowned
refs (4.6), the context provider form (5.1), the store import, draft setters and `snapshot` (5.2), and the 1.x
names of step 6.

**Carried over from the 2026-10-20 verification against the 1.x documentation and not re-read for 2.x:** step 1.1
and 1.3, step 2.1 and 2.3, the derived-function half of 3.1, the "not in event handlers or timers" limit of 4.3, and
the handler-not-reactive rule of 4.4. The documentation site now describes 2.x and the 1.x pages moved, so those
stamps point at pages that changed. **Removed on 2026-12-10 for lack of a source read for 2.x:** the `Portal`
wrapper and `isSVG` detail, the `[handler, data]` array form, the `style` attribute rules, the statements that
effect order is not guaranteed and that effects nest independently, and the module-level signal as the first
choice for shared state. **Not read, a stated gap:** async data (`Loading`, async memos, `isPending`, `refresh`),
`action` and the optimistic helpers, directives as `ref` factories, server rendering and hydration, SolidStart, the
router, TypeScript configuration (`jsxImportSource` is now `@solidjs/web`), and testing. Refresh with
`skills/source-freshness` on the next major. Never run on real work.
