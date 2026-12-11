# Runbook: HostDiskWillFillIn24Hours

**Severity:** warning
**Meaning:** Based on the last 6 hours, a filesystem will be full within 24 hours.

## Triage
1. Confirm current usage: `df -h <mountpoint>`
2. Find the biggest directories: `sudo du -xh <mountpoint> --max-depth=2 | sort -rh | head -20`
3. Usual suspects: application logs, Docker images and volumes (`docker system df`), database files, core dumps.

## Resolution
- Rotate or compress logs, prune unused Docker data (`docker system prune` after checking)
- Expand the volume if growth is expected
- Add retention or rotation so it doesn't happen again
