# Conceptual Attack Chain and MITRE ATT&CK Mapping

This is a defensive mapping of a hypothetical scenario. It does not claim that every stage occurs in every incident.

| Conceptual stage | Defensive interpretation | Public mapping |
|---|---|---|
| Malicious email reaches a user | Email-based initial access attempt | T1566 Phishing |
| Message contains a link | User may be directed to an untrusted destination | T1566.002 Spearphishing Link |
| Message contains an attachment | User may be induced to open a file | T1566.001 Spearphishing Attachment |
| Trusted identity is impersonated or abused | Investigate sender authenticity and account activity | Related to phishing; exact mapping depends on evidence |
| Abnormal recipient relationships appear | Behavioral analytic, not a standalone ATT&CK technique | Organization-defined detection analytic |
| Recipient interacts with message | Correlate mail, identity, web, and endpoint telemetry | MITRE DET0107 provides a link-detection analytic example |

## Important distinction

MITRE ATT&CK documents phishing techniques and detection strategies. It does **not** establish "AI Email-Relationship Propagation Worm" as a named technique or malware family. Keep that distinction explicit in the report and presentation.

## Defensive event timeline

1. Mail gateway records inbound/outbound message metadata.
2. Relationship analytics compares sender-recipient edges against historical baselines.
3. Identity monitoring checks sign-ins, sessions, and mailbox configuration changes.
4. URL/attachment controls inspect risky content.
5. Endpoint and web telemetry are correlated if a recipient interacts with a message.
6. An analyst validates the alert and coordinates containment.

## Sources

- https://attack.mitre.org/techniques/T1566/
- https://attack.mitre.org/techniques/T1566/001/
- https://attack.mitre.org/techniques/T1566/002/
- https://attack.mitre.org/detectionstrategies/DET0107/
