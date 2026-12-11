# Roadmap

## Metrics
- [x] Prometheus, node-exporter, cAdvisor
- [ ] Spring Boot Actuator/Micrometer scrape for the Ticketing API
- [ ] Blackbox exporter for HTTP and SSL checks
- [ ] MySQL exporter
- [ ] Recording rules for expensive dashboard queries

## Alerting
- [x] Node alert rules with promtool unit tests
- [x] Alertmanager routing and inhibition
- [ ] Container alerts (restarts, OOM, high memory) from cAdvisor
- [ ] SLO burn-rate alerts for API availability and latency
- [ ] Runbooks for every alert

## Dashboards
- [x] Node overview
- [ ] Containers dashboard
- [ ] Application (RED: rate, errors, duration) dashboard

## Logs & traces
- [ ] Loki + Promtail for container logs, with a Grafana datasource
- [ ] Tempo + OpenTelemetry Collector for traces

## Kubernetes
- [ ] kube-prometheus-stack Helm values for the k8s-platform cluster
