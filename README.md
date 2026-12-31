# Observability Stack

![Validate](https://github.com/zaidnilawfer/observability-stack/actions/workflows/validate.yml/badge.svg)
![Prometheus](https://img.shields.io/badge/Prometheus-2.54-E6522C)
![Grafana](https://img.shields.io/badge/Grafana-11-F46800)

A self-hosted monitoring and alerting stack. **Prometheus** collects metrics,
**Alertmanager** routes alerts, and **Grafana** ships dashboards as code,
with host metrics from node-exporter, container metrics from cAdvisor and
outside-in checks of endpoints and TLS certificates from the blackbox exporter.
Alert rules are unit-tested and every alert links to a runbook.

## Architecture

```mermaid
flowchart LR
    NE[node-exporter<br/>host metrics] --> P[Prometheus]
    CA[cAdvisor<br/>container metrics] --> P
    BB[blackbox exporter<br/>HTTP · TLS · TCP probes] --> P
    P -- rules --> AM[Alertmanager]
    AM -- critical / default --> WH[Webhook<br/>Slack · Discord · PagerDuty]
    P --> G[Grafana<br/>provisioned dashboards]
```

## Quick start

```bash
cp .env.example .env            # set GRAFANA_ADMIN_PASSWORD
docker compose up -d
```

| Service | URL |
| --- | --- |
| Grafana | http://localhost:3000 (dashboard: *Infrastructure → Node overview*) |
| Prometheus | http://localhost:9090 |
| Alertmanager | http://localhost:9093 |

Reload Prometheus after editing rules: `curl -X POST localhost:9090/-/reload`

## Alerts

| Alert | Severity | Condition | Runbook |
| --- | --- | --- | --- |
| `InstanceDown` | critical | target unreachable for 2m | [instance-down](runbooks/instance-down.md) |
| `HostHighCpuUsage` | warning | CPU above 85% for 10m | [high-cpu](runbooks/high-cpu.md) |
| `HostLowMemory` | warning | under 10% memory available for 5m | [low-memory](runbooks/low-memory.md) |
| `HostDiskWillFillIn24Hours` | warning | `predict_linear` says disk full within 24h | [disk-filling](runbooks/disk-filling.md) |
| `EndpointDown` | critical | blackbox probe failing for 2m | [endpoint-down](runbooks/endpoint-down.md) |
| `EndpointSlow` | warning | 5m average probe time above 2s | [endpoint-slow](runbooks/endpoint-slow.md) |
| `SSLCertExpiringSoon` | warning | certificate expires in under 14 days | [ssl-cert-expiry](runbooks/ssl-cert-expiry.md) |
| `SSLCertExpiryCritical` | critical | certificate expires in under 3 days | [ssl-cert-expiry](runbooks/ssl-cert-expiry.md) |
| `ContainerRestarting` | warning | 3+ restarts in 15m (crash loop) | [container-restarting](runbooks/container-restarting.md) |
| `ContainerOomKilled` | warning | OOM kill in the last 10m | [container-oom](runbooks/container-oom.md) |
| `ContainerHighMemory` | warning | working set above 90% of the memory limit for 5m | [container-oom](runbooks/container-oom.md) |

### Adding an endpoint to monitor

Add the URL to [`prometheus/targets/http.yml`](prometheus/targets/http.yml),
or to [`https.yml`](prometheus/targets/https.yml) to also track certificate
expiry. Prometheus picks up the change automatically, with no reload needed.

Every alert links to a runbook, and CI enforces this with
[`scripts/check_runbooks.py`](scripts/check_runbooks.py).

Alertmanager groups by `alertname` and `instance`, sends critical alerts to
their own receiver with a shorter repeat interval, and **inhibits warnings**
for an instance that is already down.

## Recording rules

Expensive expressions are precomputed in
[`prometheus/rules/node-recording.rules.yml`](prometheus/rules/node-recording.rules.yml)
and the dashboards read those series. Names follow the Prometheus
`level:metric:operations` convention:

| Series | Meaning |
| --- | --- |
| `instance:node_cpu_utilisation:ratio_rate5m` | CPU busy ratio (0-1) per host, from a 5m rate of idle time |
| `instance:node_memory_utilisation:ratio` | 1 - MemAvailable / MemTotal |
| `instance_mountpoint:node_filesystem_utilisation:ratio` | Disk used ratio per mount (tmpfs and overlay excluded) |
| `instance:node_network_{receive,transmit}_bytes:rate5m` | Bytes/s per host, excluding loopback and container bridges |

## Testing

Alert rules have `promtool` unit tests next to them in
[`prometheus/rules/`](prometheus/rules). On every push, CI also checks the
Prometheus config, the blackbox exporter modules, the Alertmanager config,
the dashboard JSON and the compose file.

```bash
docker run --rm -v "$PWD/prometheus/rules:/rules" -w /rules --entrypoint promtool \
  prom/prometheus:v2.54.1 test rules node.rules.test.yml probes.rules.test.yml containers.rules.test.yml
```

See the [roadmap](ROADMAP.md).
