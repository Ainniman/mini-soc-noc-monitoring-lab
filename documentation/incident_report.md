# Security Incident Report

## 1. Incident Overview

Incident Name: Repeated Failed SSH Login Attempts
Incident Type: Suspicious Authentication Activity
Severity: HIGH
Status: Simulated - Under Investigation

## 2. Detection Details

Source IP: 192.168.1.105
Target System: Kali Linux
Service: SSH
Total Failed Attempts: 5

## 3. Investigation Findings

- Multiple failed SSH login attempts were detected.
- All five attempts originated from the same IP address.
- The attempts involved invalid usernames.
- The Python log analyzer classified the activity as HIGH severity.

## 4. Impact Assessment

No successful unauthorized login was observed
in the supplied sample log.

## 5. Recommended Actions

- Investigate the source IP.
- Review SSH authentication logs.
- Disable password authentication if appropriate.
- Use SSH keys and strong authentication.
- Monitor repeated failed login attempts.

## 6. Conclusion

The Python SOC analyzer successfully detected
repeated failed SSH login attempts and generated
a HIGH severity alert.
