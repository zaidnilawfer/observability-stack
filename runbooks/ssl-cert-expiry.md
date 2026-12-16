# Runbook: SSLCertExpiringSoon / SSLCertExpiryCritical

**Severity:** warning (under 14 days), critical (under 3 days)
**Meaning:** The earliest-expiring certificate in the chain served by the endpoint is close to expiry.

## Triage
1. Confirm the expiry date:
   `echo | openssl s_client -servername <host> -connect <host>:443 2>/dev/null | openssl x509 -noout -enddate`
2. Find who issues the certificate: ACM, Let's Encrypt (cert-manager or certbot), or a manual purchase.
3. If it's auto-renewed, find out why renewal didn't happen:
   - cert-manager: `kubectl describe certificate <name>` and check for failed challenges
   - certbot: `sudo certbot renew --dry-run` and check the systemd timer or cron job
   - ACM: DNS validation records may have been removed

## Resolution
Renew or reissue the certificate, deploy it, then check the new expiry with the openssl command above.
Fix the renewal automation so it doesn't happen again.
