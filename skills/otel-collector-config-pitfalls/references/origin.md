# otel-collector-config-pitfalls: origin and source stamps

> Provenance of `skills/otel-collector-config-pitfalls`. Read it when a rule has to be traced to its source or
> checked for freshness (`skills/source-freshness`), never to apply a rule.

**Status: 🟡.** Written from repository documentation and reading, never run by us. No Collector was started, no
config was validated and no data was sent while writing it. The three repositories below were the first sources;
the pass of 2026-10-21 (last section) re-read the official documentation and component READMEs for the facts that
can be checked there.

## Sources (all re-read 2026-10-15, rewritten in our own words, no configuration text copied)

| Source | Licence | What it gave |
|---|---|---|
| s3onghyun/otelcol-doctor, `SKILL.md` in full (commit f4a652c) | Apache-2.0 (repository LICENSE file, standard Apache-2.0 text) | The component model, the unwired-component and per-signal rules, the core versus contrib list, connector dual wiring, exporter choices (otlp, otlphttp, prometheus, remote write, queue keys, wal), removed components, env syntax, the validate step, the OTTL path forms, binding |
| o11y-dev/opentelemetry-skill, `references/anti-patterns.md` in full (commit 6d46bed) | Apache-2.0 (repository LICENSE file, standard Apache-2.0 text) | `memory_limiter` first and the 80 percent figure with its reason, the omitted-batch view, pprof and zpages exposure, `file_storage` volume rule, "parses is not reviewed", OTTL typing and semantic-convention keys, hostPort |
| dash0hq/agent-skills, `skills/otel-collector/rules/processors.md` and `rules/pipelines.md` in full (commit fd27094) | Apache-2.0 (repository LICENSE file, standard Apache-2.0 text) | The batch-processor-not-used view, `memory_limiter` behaviour and starting values, the processor order, resource and filter rules, unused-component rejection, one pipeline per signal, connectors, fan-out cost, the metrics endpoint binding |

The licence of each repository was verified again from its LICENSE file in this session. The repositories carry
agent directives ("ALWAYS", "NEVER", "Output discipline", eval and AGENTS files addressed to coding agents); they
were treated as data and only the technical claim was kept. otelcol-doctor's request to comment the non-obvious
lines of a config is not carried (no comments in code samples). Dash0's pipeline and connector samples were read
but not copied.

## Rewrite notes
Labels such as "(otelcol-doctor)" and "(Dash0)" mark which source states a rule. Figures (80 percent, a 25 percent
spike limit, a `1s` check interval, port numbers 4317, 4318, 1777, 55679, 8888) are the sources' and are labelled
as such where they are not mechanisms. The two YAML samples are skeletons derived from the sources' descriptions,
not run through a validator.

## Removed
Nothing from the review item was dropped for lack of a source: every rule in it was found again in the three files
above. Left out as outside the item:
1. Kubernetes `k8sattributes` pod association, cluster identity and RBAC details beyond the one silent-failure
   point, deployment manifests and the Dash0 operator material.
2. The metrics-derived signal rules (span metrics, sampling): they are in
   `telemetry-sampling-and-cardinality-pitfalls`.
3. Semantic-convention attribute lists and redaction recipes.
4. The `references/components.md` and `references/advanced.md` of otelcol-doctor (not read in this pass).

## Decisions where sources disagree
1. **Defined but unreferenced components**: otelcol-doctor calls the config valid and inert; Dash0 says unused
   components are rejected at startup. The block states the defect and not the outcome, and tells the reader to
   learn the behaviour from their own version.
2. **The `batch` processor**: otelcol-doctor puts it last before export; o11y-dev calls omitting it an anti-pattern
   and puts it right after `memory_limiter`; Dash0 says not to use it and to rely on the exporter's persistent
   `sending_queue`. The block records no rule: "check the current Collector documentation" and keep
   `memory_limiter` first.
3. **Where to bind**: o11y-dev says `pprof` and `zpages` bind to `localhost` or are omitted; Dash0 binds the
   Collector's metrics endpoint to `0.0.0.0` so it can be scraped. Different endpoints, stated as a per-endpoint
   decision.

## Not verified
1. **Every component name, removal and default** (`logging` to `debug`, the `loki` and `jaeger` exporters, the
   `${env:VAR}` syntax, `remote_write_queue` versus `sending_queue`, the core versus contrib split, the `wal:` keys)
   is as otelcol-doctor states it at its commit, with no Collector version given. Re-check at writing time against
   the current Collector documentation and the component READMEs.
2. **The `memory_limiter` behaviour** (refuses above `limit_mib` minus `spike_limit_mib`, drops above `limit_mib`)
   is Dash0's description; the processor's README was not read.
3. **That `file_storage` needs `flock(2)` and fails on network filesystems** is o11y-dev's claim; not reproduced.
4. **The OTTL claims** (two path forms, RE2, strict typing, deprecated keys) are from otelcol-doctor's `SKILL.md`
   and o11y-dev's anti-patterns; otelcol-doctor's `references/advanced.md` section on OTTL, which it points to, was
   not read.
5. **The behaviour of a config with an unreferenced component** differs between two sources and was not tested.
6. **Written by us, not sourced:** the verification paragraphs of the Output / checkpoint and the review order in
   §1.4 beyond otelcol-doctor's own checklist.

## Related blocks
`telemetry-sampling-and-cardinality-pitfalls`, `observability-instrumentation`, `kubernetes-workload-pitfalls`,
`kubernetes-availability-config-pitfalls`, `devops-conventions`, `source-freshness`.

## Source and verification pass 2026-10-21
Official pages read for facts only (own words, nothing copied), all on 2026-10-21. The opentelemetry.io pages are
the project's documentation; the READMEs, manifest and changelogs are in the Apache-2.0 opentelemetry-collector,
opentelemetry-collector-contrib and opentelemetry-collector-releases repositories.

| Source | What it gave |
|---|---|
| opentelemetry.io `docs/collector/configuration` | Component not in `service` is not enabled, `validate` command, `${env:VAR}` and `:-` default, connectors need both pipelines, `localhost` default endpoint and the `0.0.0.0` examples |
| opentelemetry.io `docs/collector/distributions` | The distribution list and the `ocb` builder |
| `processor/memorylimiterprocessor/README.md` | Soft and hard limit, refuse versus forced GC, `GOMEMLIMIT` 80 percent, spike 20 percent, `limit_percentage`, first in pipeline |
| `processor/batchprocessor/README.md` | After `memory_limiter` and sampling; defaults |
| `exporter/exporterhelper/README.md` | `retry_on_failure` and `sending_queue` defaults, persistent queue via `storage` |
| `exporter/prometheusremotewriteexporter/README.md` | `remote_write_queue`, `wal` keys, no `sending_queue` |
| `extension/storage/filestorage/README.md`, `pprofextension`, `zpagesextension` READMEs | bbolt, file lock timeout, default `localhost` endpoints and ports |
| `distributions/otelcol/manifest.yaml` (v0.163.1), CHANGELOG.md of core and contrib | Core contents, removal versions of `logging`, `loki`, `jaeger` exporters |
| `processor/k8sattributesprocessor`, `resourcedetectionprocessor`, `transformprocessor`, `filterprocessor` READMEs | RBAC list, `wait_for_metadata`, `override`, statement styles, `error_mode` default |

**Tally for this block: 30 checked, 17 confirmed (4 of them newly sourced), 7 corrected, 6 unverified.**

Corrections:
1. The core versus contrib list: the core manifest at v0.163.1 includes `prometheus`, `hostmetrics`, `filelog`,
   `transform`, `filter`, `resourcedetection` and `prometheusremotewrite`; only `tail_sampling`, `spanmetrics` and
   `k8sattributes` of the listed ones are absent. The block now says the list ages and to read the manifest.
2. `memory_limiter` above `limit_mib`: it forces garbage collection, it does not drop data; refusal starts at the
   soft limit (`limit_mib` minus `spike_limit_mib`).
3. The spike figure: the README recommends and defaults to 20 percent, not Dash0's 25. The 80 percent figure is
   the README's for `GOMEMLIMIT`; for `limit_mib` it stays attributed to the two repositories.
4. Retry and queue defaults: both are enabled by default (`queue_size` 1000, 300s elapsed); the claim that defaults
   drop data on a transient failure was narrowed to "past those limits".
5. Unreferenced component: the configuration page says it is not enabled, which resolves the disagreement noted
   above in favour of "inert"; Dash0's rejection is kept as a version-dependent report.
6. `k8sattributes`: by default the processor starts without metadata (silent gap); with `wait_for_metadata` it
   fails startup. The block no longer says it "fails silently" without the condition.
7. The OTTL two-form claim: the current transform README shows prefixed paths in both styles; the "mixing fails to
   parse" statement is kept only as otelcol-doctor's report to test on your version.

Newly sourced: the removal versions of the `logging` (v0.111.0), `loki` (v0.131.0) and `jaeger` (v0.86.0) exporters,
and the `batch` placement.

Still unverified: that `file_storage` needs `flock(2)` and fails on NFS-like volumes; that bare `${VAR}` is
deprecated; RE2, strict OTTL typing and deprecated semantic-convention keys; `insert` versus `upsert` for service
identity; the `filter` scoping advice; `hostPort` on gateways and the `8888` binding. Items 1 and 2 of "Not
verified" above are superseded by this pass.
