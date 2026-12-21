# Runbook: ContainerRestarting

**Severity:** warning
**Meaning:** A container got a new start time 3 or more times in 15 minutes. It's probably in a crash loop.

## Triage
1. Check how it exited:
   `docker inspect <name> --format '{{.State.ExitCode}} {{.State.OOMKilled}} {{.State.Error}}'`
   (Kubernetes: `kubectl describe pod <pod>`, under *Last State*)
2. Read the logs from before the restart:
   `docker logs --tail 200 <name>` / `kubectl logs <pod> --previous`
3. What the exit code usually means:
   - **137:** killed by SIGKILL, usually the OOM killer. See [container-oom](container-oom.md).
   - **1 or another non-zero code:** the application crashed. Look for a stack trace or a missing config value or secret.
   - **143:** SIGTERM, a normal stop. Check whether something keeps restarting it, like a failing health check.

## Resolution
Fix the cause (config, dependency or memory limit). If a recent deploy caused it, roll back first and investigate after.
