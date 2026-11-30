# otel-collector-config-pitfalls §2 — Processors and memory

Processors run in the listed order, and the order is load-bearing. The first processor decides whether a burst is
shed or kept in memory until the process dies.

## 2.1 memory_limiter
1. **`memory_limiter` is the first processor in every pipeline that can be flooded.** It has to see data before
   anything buffers it; with another processor ahead of it, memory grows unchecked during a burst or back-pressure
   before the limiter can shed load (otelcol-doctor; o11y-dev; Dash0).
2. **Keep the limiter's hard limit below the container's memory limit.** The memory_limiter README recommends
   `limit_percentage` in containers, so the host decides the figure, and `GOMEMLIMIT` at 80 percent of the hard
   limit as well. It says total process memory is typically about 50 MiB above `limit_mib`, and that incoming
   data can use memory before the limiter rejects it, notably from non-OTLP receivers. o11y-dev and Dash0 put
   `limit_mib` itself at about 80 percent of the container limit; that figure is theirs, not the README's.
   Above the container limit the container is OOM-killed with no graceful shedding (o11y-dev).
3. **How it behaves (memory_limiter README).** `limit_mib` is the hard limit, and the soft limit is `limit_mib` minus
   `spike_limit_mib`. Above the soft limit the processor refuses data by returning a non-permanent error to the
   component before it, which is expected to retry. Above the hard limit it also forces garbage collection;
   it does not itself drop data, and data is lost only if the sender does not retry. Recommended values in the
   README: a `check_interval` of 1 second (default 0s) and `spike_limit_mib` at about 20 percent of the hard limit
   (also its default). Dash0's 25 percent differs; either is a starting point, not a measurement for your load.
4. **The pod's own limit is a separate setting that has to agree.** Where memory also scales with a sampler's
   buffer, size the container limit first and derive `limit_mib` from it
   (`telemetry-sampling-and-cardinality-pitfalls` §1.2). Resource limits for the pod itself are in
   `kubernetes-workload-pitfalls` §3.

## 2.2 The batch processor: not settled here
1. **The sources disagree, and between two of them on where.** otelcol-doctor puts `batch` last, just before
   export; o11y-dev calls omitting it an anti-pattern and puts it immediately after `memory_limiter`, because
   without it every item is exported on its own and throughput drops. Dash0 says not to use the `batch` processor
   at all: it buffers in memory, so a crash loses what it holds, and Dash0 relies instead on the exporter's
   `sending_queue` with persistent storage (§3.2).
2. **Decision: this block records no rule on `batch`.** Check the current Collector documentation for the status of
   the processor and for exporter-level batching in the version you run, write the choice and the reason down in
   the review, and re-check on upgrade. Whatever is chosen, `memory_limiter` stays first (§2.1). For orientation, the batch processor README says to define `batch`
   after `memory_limiter` and after any sampling processors; its defaults are `send_batch_size` 8192 and a
   `timeout` of 200ms.

## 2.3 The rest of the order
Dash0's order is one source's sequence, not a rule of the Collector: `memory_limiter`, then `resourcedetection` and
`k8sattributes`, then `resource`, then redaction processors, then other `transform` and `filter` processors.
1. **Redaction runs after enrichment and before the exporters**, so it sees every attribute that has been set
   (Dash0).
2. **Keep SDK-set attributes**: `resourcedetection` with `override: false` preserves what the application set, and
   `insert` rather than `upsert` for the service identity attributes keeps the SDK's value. Overwriting them
   disconnects telemetry from the service that produced it (Dash0; the `resourcedetection` README has the
   `override` setting and says a detector that fails stops the Collector from starting).
3. **`k8sattributes` needs RBAC** on the Collector's service account: `get`, `watch` and `list` on pods and
   namespaces, plus nodes and jobs for some extractions (k8sattributes README). By default the processor reports ready before any
   metadata is synced, so telemetry sent in that window is not enriched; `wait_for_metadata` makes startup wait
   and fail if the sync does not complete (k8sattributes README). Check for missing `k8s.*` attributes after a rollout, and do not
   treat a healthy pod as proof the permissions are right.
4. **A `filter` that drops a metric is scoped to the instrumentation scope that produces it** as well as the
   name; a name-only filter can drop a legitimate metric of the same name from another source (Dash0).

## 2.4 OTTL in transform and filter
1. **There are two statement forms, and the path syntax differs between them in older releases.** The current
   transform README shows a basic list whose paths carry the context prefix (`span.attributes[...]`) and an
   advanced group form with optional `conditions`, `error_mode` and `shared_cache`; it infers the context from the
   prefixes (transform README). otelcol-doctor says paths inside an explicit `context: span` block are bare and that mixing the
   two forms fails to parse; the README at the version above does not state this, so pick one form per list and
   test it on your version.
2. **Set `error_mode` explicitly.** The transform and filter processors default to `ignore`, which logs a
   statement error and carries on (transform README; filter README), so a failing statement is easy to miss. The regular expressions are
   RE2, which has no lookahead (otelcol-doctor; not checked against the OTTL README).
3. **OTTL is strictly typed.** Setting an attribute to a boolean and then matching it with `IsMatch(..., "true")`
   fails silently. Use the `Int()`, `String()` and `Bool()` converters explicitly (o11y-dev).
4. **Use current semantic-convention keys**: `http.response.status_code`, not `http.status_code`. A deprecated key
   leaves gaps where a backend normalizes to the current names (o11y-dev). The key renames are version-bound;
   check the convention version the SDKs emit.
5. **Validate every OTTL change with the validator** (§1.4), and remember that the type mismatches above fail
   silently, so a config that validates has not shown that its statements match anything (o11y-dev).
