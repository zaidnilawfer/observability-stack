# Roadmap

## Metrics
- [x] Prometheus, node-exporter, cAdvisor
- [ ] Spring Boot Actuator/Micrometer scrape for the Ticketing API
- [x] Blackbox exporter for HTTP and SSL checks
- [ ] MySQL exporter
- [x] Recording rules for expensive dashboard queries

## Alerting
- [x] Node alert rules with promtool unit tests
- [x] Alertmanager routing and inhibition
- [x] Container alerts (restarts, OOM, high memory) from cAdvisor
- [ ] SLO burn-rate alerts for API availability and latency
- [x] Runbooks for every alert (enforced in CI)

## Dashboards
- [x] Node overview
- [ ] Containers dashboard
- [ ] Application (RED: rate, errors, duration) dashboard

## Logs & traces
- [ ] Loki + Promtail for container logs, with a Grafana datasource
- [ ] Tempo + OpenTelemetry Collector for traces

## Kubernetes
- [ ] kube-prometheus-stack Helm values for the k8s-platform cluster
