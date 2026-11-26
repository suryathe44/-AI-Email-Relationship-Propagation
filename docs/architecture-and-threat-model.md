# Architecture and Threat Model

## System view

```text
             DEFENDER TELEMETRY (authorized logs only)
   +----------------+  +------------------+  +----------------+
   | Email gateway  |  | Identity provider|  | Endpoint / EDR |
   | metadata       |  | sign-in events   |  | process events |
   +-------+--------+  +--------+---------+  +--------+-------+
           |                    |                     |
           +--------------------+---------------------+
                                |
                       +--------v---------+
                       | Correlation and  |
                       | relationship     |
                       | baseline engine  |
                       +--------+---------+
                                |
                       +--------v---------+
                       | Alert / analyst  |
                       | investigation    |
                       +------------------+
```

## Trust boundaries

| Boundary | Data | Defensive concern |
|---|---|---|
| Mail service | Sender, recipient, timestamp, headers | Unauthorized account use; unusual outbound activity |
| Identity provider | Sign-ins, MFA, sessions, OAuth grants | Account takeover indicators |
| Endpoint | Process, file, network telemetry | Suspicious activity after user interaction |
| Analyst platform | Correlated alerts | Access control, retention, auditability |

## Assets

- User and organizational identities
- Email relationship metadata
- Authentication tokens and sessions
- Business communications
- Endpoint integrity
- Domain reputation

## Threat actors and assumptions

The model assumes an unauthorized actor may gain access to an email identity or attempt sender impersonation. It does not assume any particular real malware family. AI-assisted text generation is treated as a possible adversary capability, not a proven attribute of a specific campaign.

## Security objectives

1. Detect abnormal sender-recipient behavior.
2. Avoid storing full message content unless policy and investigation require it.
3. Correlate independent signals before high-impact response.
4. Keep the analysis read-only and auditable.
5. Reduce false positives through per-account baselines and analyst review.

## Out of scope

- Account compromise instructions
- Contact harvesting
- Automated email generation or sending
- Self-replication or propagation code
- Payload delivery or execution
- Evasion, persistence, or credential theft
