# Observability Stack

![Validate](https://github.com/zaidnilawfer/observability-stack/actions/workflows/validate.yml/badge.svg)
![Prometheus](https://img.shields.io/badge/Prometheus-2.54-E6522C)
![Grafana](https://img.shields.io/badge/Grafana-11-F46800)

A self-hosted monitoring and alerting stack. **Prometheus** collects metrics,
**Alertmanager** routes alerts, and **Grafana** ships dashboards as code,
with host metrics from node-exporter and container metrics from cAdvisor.
Alert rules are unit-tested and every alert links to a runbook.

## Architecture

```mermaid
flowchart LR
    NE[node-exporter<br/>host metrics] --> P[Prometheus]
    CA[cAdvisor<br/>container metrics] --> P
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
| `HostHighCpuUsage` | warning | CPU above 85% for 10m | – |
| `HostLowMemory` | warning | under 10% memory available for 5m | – |
| `HostDiskWillFillIn24Hours` | warning | `predict_linear` says disk full within 24h | [disk-filling](runbooks/disk-filling.md) |

Alertmanager groups by `alertname` and `instance`, sends critical alerts to
their own receiver with a shorter repeat interval, and **inhibits warnings**
for an instance that is already down.

## Testing

Alert rules have `promtool` unit tests in
[`prometheus/rules/node.rules.test.yml`](prometheus/rules/node.rules.test.yml).
CI also checks the Prometheus config, the Alertmanager config, the
dashboard JSON and the compose file on every push.

```bash
docker run --rm -v "$PWD/prometheus/rules:/rules" -w /rules --entrypoint promtool \
  prom/prometheus:v2.54.1 test rules node.rules.test.yml
```

See the [roadmap](ROADMAP.md).
