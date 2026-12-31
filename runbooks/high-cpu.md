# Runbook: HostHighCpuUsage

**Severity:** warning
**Meaning:** Average CPU usage on a host has been above 85% for 10 minutes.

## Triage
1. Find what's using the CPU:
   `top -o %CPU` (or `ps -eo pid,user,pcpu,comm --sort=-pcpu | head`).
   With the scripts repo installed: `system-snapshot.sh -n 10 -p`.
2. Check whether the load is expected: a traffic spike, a batch job, a backup
   or a deploy. Compare with the time of day in Grafana's *Node overview*.
3. Check steal time (`%st` in `top`). If it's high, the cloud hypervisor is
   starving the VM, which is a noisy neighbour or an undersized instance, not
   your app.
4. For containers, `docker stats` / `kubectl top pods` shows which container
   is responsible.

## Common causes
- A real traffic increase (the fix is scaling, not tuning)
- A runaway process or an infinite loop after a deploy
- Heavy GC in a JVM that's short of memory. Check the GC logs, because
  low memory often shows up as high CPU.
- Cron jobs or backups all starting at the same minute

## Resolution
- **Load-driven:** scale out (more instances, or let the HPA add pods) or
  scale up the instance type.
- **Regression after a deploy:** roll back, then profile.
- **Scheduled jobs:** spread their start times.
