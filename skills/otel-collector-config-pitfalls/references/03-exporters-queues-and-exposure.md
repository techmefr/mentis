# otel-collector-config-pitfalls §3 — Exporters, queues and exposure

An exporter that is wired and validated can still drop data on a restart, ship it to the wrong port, or sit on a
volume that corrupts its queue. And the receiving side can listen on the wrong interface.

## 3.1 Pick the exporter
1. **`otlp` is OTLP over gRPC (default port 4317); `otlphttp` is OTLP over HTTP (port 4318).** Match the backend's
   protocol and port (otelcol-doctor).
2. **The `prometheus` exporter is pull**: the Collector exposes an endpoint for Prometheus to scrape. **The
   `prometheusremotewrite` exporter is push**: the Collector sends to a remote-write endpoint. They are not
   interchangeable (otelcol-doctor).
3. **`debug` is the console exporter**; raise its verbosity while debugging (otelcol-doctor).
4. **Removed or renamed components, as otelcol-doctor states them** (no Collector version is given; check the
   current documentation before relying on any of these):
   - the `logging` exporter is removed in favour of `debug` (core changelog entry in v0.111.0, core CHANGELOG);
   - the dedicated `loki` exporter was removed from contrib in v0.131.0: send OTLP over `otlphttp` to the
     backend's native OTLP endpoint (contrib changelog, contrib CHANGELOG);
   - the `jaeger` exporter is gone, removed from contrib in v0.86.0: send `otlp` or `otlphttp`. The `jaeger`
     receiver still exists (it is in the core manifest of core otelcol manifest) for ingesting legacy spans during a migration;
   - `${env:VAR}` is the documented environment syntax, with `${env:VAR:-default}` for a default (OTel configuration page). That bare
     `${VAR}` is deprecated is otelcol-doctor's claim and was not found on that page.

## 3.2 Queues and durability
1. **A production exporter needs retry and a queue, sized and decided on purpose.** In the exporter helper
   (exporterhelper README) `retry_on_failure` and `sending_queue` are both enabled by default, with `max_elapsed_time` 300s and
   `queue_size` 1000; data is dropped when the queue is full (or, for a persistent queue, when its storage cannot
   take more) unless `block_on_overflow` is set. otelcol-doctor's statement that the defaults drop data on a
   transient failure holds only past those limits, and an in-memory queue is lost on a restart.
2. **The queue key is per exporter.** `otlp` and `otlphttp` use `sending_queue`, with `storage: file_storage/...`
   added when losing data on restart is unacceptable (exporterhelper README). `prometheusremotewrite` uses `remote_write_queue`
   (default enabled, `queue_size` 10000) and its README says it does not support `sending_queue`; that it
   rejects the key at startup is otelcol-doctor's observation.
3. **If validation rejects a queue key, look up that exporter's own key**; do not conclude it has no queue and
   ship it with retry only (otelcol-doctor).
4. **`remote_write_queue` is memory-only**: the exporter README says its queue is lost on a restart unless the
   `wal` is configured (prometheusremotewrite README). The `wal:` block has `directory`, `buffer_size` (default 300) and
   `truncate_frequency` (default 1m); or the path can move to `otlphttp` with `sending_queue.storage` against an
   OTLP-capable backend (otelcol-doctor).
5. **A `file_storage` queue goes on a `ReadWriteOnce` block-backed volume, never on NFS, EFS, CephFS in a network
   mode or any `ReadWriteMany` volume.** `file_storage` uses bbolt, which needs byte-level `flock(2)` locking those
   filesystems do not provide reliably, and the database can be corrupted on a multi-writer or failover (o11y-dev;
   the `file_storage` README confirms bbolt and has a `timeout` for the file lock, but does not mention
   network filesystems, so the volume rule is not independently confirmed).
6. **Shape of an exporter queue with persistent storage** (Dash0's pattern):

```yaml
exporters:
  otlphttp:
    endpoint: https://backend.example.test:4318
    sending_queue:
      enabled: true
      queue_size: 5000
      storage: file_storage

extensions:
  file_storage:
    directory: /var/lib/otelcol/queue

service:
  extensions: [file_storage]
```

## 3.3 What listens where
1. **A receiver bound to `localhost` misses traffic from other containers**, which need `0.0.0.0`; bound to
   `0.0.0.0` it is a security concern where the network is shared (otelcol-doctor; the configuration page
   says the Collector defaults to `localhost`).
2. **`pprof` (port 1777) and `zpages` (port 55679) on `0.0.0.0` let any workload on the network extract runtime
   data or profile the Collector.** Both extensions default to `localhost` (pprof README; zpages README), and the configuration page's
   own examples bind them to `0.0.0.0` for convenience (OTel configuration page). Bind them to `localhost` or leave them out in
   production (o11y-dev).
3. **The Collector's own metrics endpoint is a separate case.** Dash0 binds it to `0.0.0.0:8888` because
   Prometheus cannot scrape `localhost` inside a pod. The two sources pull in different directions, so decide per
   endpoint what must reach it, bind accordingly, and record it.
4. **`hostPort` on a horizontally scaled gateway Deployment is fragile**; it suits a DaemonSet agent with one pod
   per node. Use a Service for a gateway (o11y-dev).
