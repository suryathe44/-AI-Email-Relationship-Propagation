# Detection Engineering and Mitigation

## 1. Metadata-first detection

Recommended fields (subject to privacy policy and platform availability):
- event timestamp
- sender account identifier (pseudonymized where practical)
- recipient account identifier (pseudonymized where practical)
- internal/external recipient flag
- message direction
- attachment-present boolean
- URL-present boolean
- authentication result (SPF/DKIM/DMARC)
- account risk or sign-in anomaly flag

Avoid collecting full message bodies by default. Restrict access to sensitive logs and define retention periods.

## 2. Behavioral analytics

A simple first-pass analytic can flag:
- recipient count above an illustrative threshold;
- unusual increase in total messages;
- high share of first-seen sender-recipient pairs;
- new external recipients;
- concurrent identity anomalies.

No single alert should automatically prove maliciousness. Use peer-group baselines, business calendars, and analyst review.

## 3. YARA rule

`suspicious_email_relationships.yar` is a **heuristic starter** for scanning saved `.eml` text files in an authorized defensive workflow. It looks for a combination of common email header fields and suspicious language indicators. It is not AI detection, does not prove relationship abuse, and may generate false positives.

## 4. Sigma rule

`suspicious_email_burst.sigma.yml` is a generic illustrative rule for normalized email-gateway logs. Map the field names to your actual SIEM schema and validate the aggregation syntax in your Sigma backend before production use.

## 5. Prevention controls

- MFA and phishing-resistant authentication where supported.
- SPF, DKIM, and DMARC domain authentication.
- URL rewriting/reputation checks and attachment sandboxing.
- Restrict external auto-forwarding and audit mailbox rules.
- Monitor OAuth application consent and token activity.
- User reporting workflow and trusted-channel verification.
- Least privilege and rapid session revocation.

## 6. Incident response checklist

- [ ] Validate the alert against normal business activity.
- [ ] Review sign-in and MFA events for the account.
- [ ] Review mailbox rules, forwarding, delegates, and OAuth grants.
- [ ] Revoke sessions/tokens and secure the account under approved policy.
- [ ] Search for related messages and quarantine where appropriate.
- [ ] Notify recipients using a trusted communication channel.
- [ ] Correlate URL clicks, endpoint events, and network telemetry.
- [ ] Preserve logs and record actions for the incident timeline.
- [ ] Tune detection thresholds after investigation.

## Sources

- MITRE DET0107: https://attack.mitre.org/detectionstrategies/DET0107/
- NIST SP 800-177 Rev. 1: https://doi.org/10.6028/NIST.SP.800-177r1
- CISA phishing guidance: https://www.cisa.gov/sites/default/files/2023-02/phishing-infographic-508c.pdf
