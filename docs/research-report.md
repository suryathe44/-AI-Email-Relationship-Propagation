# Technical Research Report
## AI Email-Relationship Propagation Worm

**Author:** Surya Singh Chauhan  
**Internship:** RedKross Research Foundation — Task 3 Malware Research  
**Classification:** Conceptual threat model; defensive research only

## 1. Abstract

This report examines a hypothetical email-borne threat that abuses an already trusted email identity and its communication relationships. The central idea is not simply bulk spam: a compromised account may be used to contact people who already communicate with that account, while AI-assisted text generation could make messages appear contextually appropriate. Such a design could make conventional sender-reputation and language-quality checks less effective.

The phrase **AI Email-Relationship Propagation Worm** is treated in this report as an assigned conceptual research topic. It is not asserted to be a known malware family or a standardized taxonomy. The report derives its defensive analysis from documented phishing and spearphishing behaviors, especially MITRE ATT&CK T1566 and its sub-techniques.

## 2. Research objectives

- Define the conceptual threat and distinguish it from ordinary phishing and email worms.
- Describe the high-level architecture and trust boundaries.
- Map plausible stages to public defensive frameworks.
- Identify telemetry useful for detection while minimizing private-content collection.
- Provide safe, reproducible analysis using synthetic email-event metadata.
- Recommend prevention, detection, response, and recovery controls.

## 3. Methodology

This is desk-based threat modeling, not live malware analysis. The method is:

1. Review authoritative public references from MITRE ATT&CK, NIST, and CISA.
2. Separate documented techniques from hypothetical AI-specific extensions.
3. Model email identities and sender-recipient relationships as a graph.
4. Create fictional event metadata for a controlled demonstration.
5. Implement a read-only analyzer that flags illustrative fan-out and relationship anomalies.
6. Propose YARA/Sigma starting rules and defensive controls.
7. State limitations and avoid claiming unmeasured detection performance.

No real inbox, contact list, account, email service, malware sample, or payload is used.

## 4. Terminology and scope

**Email relationship graph:** A conceptual graph in which email accounts are nodes and observed sender-to-recipient communication events are directed edges.

**Relationship abuse:** Misuse of a trusted or compromised account to communicate with existing contacts or adjacent recipients.

**AI-assisted personalization (hypothetical extension):** Use of a language model by an adversary to produce text that resembles a plausible work or personal conversation. This report does not describe how to build or deploy such a capability.

**Worm-like behavior:** A threat that attempts to extend its reach from one compromised environment or identity to additional targets. The term is used conceptually here; the demonstration does not propagate.

## 5. Conceptual architecture

A defender can model the threat using these components:

- **Identity layer:** Sender account, authentication events, mailbox rules, sign-in risk.
- **Relationship layer:** Historical sender-recipient pairs, normal communication frequency, first-seen edges.
- **Message layer:** Header anomalies, suspicious URLs or attachments, language-independent risk signals.
- **Endpoint layer:** User click events, downloaded files, and suspicious process activity after message interaction.
- **Detection layer:** Correlation of events and risk scoring.
- **Response layer:** Session revocation, account recovery, message quarantine, recipient notification, and investigation.

The hypothetical adversary objective is to exploit trust in an established identity. The defensive design should not rely on a single signal such as spelling quality or a sender display name.

## 6. High-level behavior analysis

A conceptual incident may include the following broad phases:

1. **Initial account or environment compromise:** An account becomes accessible to an unauthorized party. This report does not cover compromise instructions.
2. **Trust-context abuse:** The identity's normal communication history may make unexpected messages appear familiar.
3. **Relationship anomaly:** New recipients, unusual recipient counts, abnormal sending rates, or unexpected time patterns appear.
4. **Message interaction:** A recipient may open a link or attachment. MITRE documents spearphishing links and attachments as initial-access techniques.
5. **Follow-on activity:** A defender may observe suspicious sign-ins, OAuth grants, endpoint changes, or outbound connections.
6. **Containment:** Revoke sessions, secure the account, remove malicious mailbox changes, quarantine related messages, and investigate affected recipients.

These are analytical stages, not executable instructions.

## 7. AI-specific considerations

AI may alter the *quality and variation* of message text, but it does not eliminate the need for a delivery channel, a trusted or spoofed identity, and recipient interaction. Defensive implications:

- Grammar and spelling checks should not be treated as primary controls.
- Content classifiers should be combined with identity and relationship telemetry.
- Privacy-preserving metadata analysis can detect abnormal communication patterns without retaining full message bodies.
- Human review remains important for high-impact actions.
- A model's output should never be treated as proof that a message is malicious or benign.

## 8. Detection hypotheses

Signals worth investigating include:

- A sender suddenly communicating with many first-time recipients.
- A sharp deviation from that sender's historical sending volume.
- A high proportion of new sender-recipient pairs in a short interval.
- Unexpected external recipients or unusual distribution patterns.
- Authentication anomalies, unfamiliar sign-in context, or suspicious mailbox-rule changes.
- Links or attachments followed by unusual endpoint or identity activity.
- Multiple recipients reporting similar messages.

These are hypotheses requiring local baseline tuning. A high fan-out event may also be a legitimate newsletter, announcement, or business process.

## 9. Safe demonstration

The repository's Python analyzer reads only `data/synthetic_email_events.csv`. It reports:
- Message count per sender.
- Unique recipients per sender.
- First-seen sender-recipient relationships.
- Senders exceeding illustrative volume or recipient thresholds.

The demonstration is intentionally non-networked and does not send, forward, generate, or modify email.

Run:

```bash
python scripts/analyze_relationships.py --input data/synthetic_email_events.csv
python -m unittest discover -s tests -v
```

## 10. Indicators of Compromise (IoCs)

There are no real campaign IoCs in this conceptual study. Do not invent domains, hashes, IP addresses, or malware-family names.

Potential **behavioral indicators** for a defender to validate:
- Abrupt increase in outbound message volume from an established account.
- New recipient relationships inconsistent with the account's baseline.
- Suspicious mailbox forwarding or inbox-rule changes.
- Authentication events inconsistent with the user's normal pattern.
- Similar suspicious URLs or attachment hashes across recipient reports.
- Related endpoint activity following a click or attachment event.

Behavioral indicators are not unique identifiers and require investigation.

## 11. Mitigation and response

**Prevent**
- Enforce MFA, preferably phishing-resistant methods where feasible.
- Apply least privilege and conditional access.
- Configure SPF, DKIM, and DMARC for domain authentication.
- Use attachment detonation/sandboxing and URL protection at the mail gateway.
- Disable legacy authentication where possible.
- Train users to report unexpected requests even when they appear to come from a known contact.

**Detect**
- Baseline sender volume and recipient relationships.
- Alert on abnormal fan-out and first-seen recipient edges.
- Correlate mail logs with identity-provider, endpoint, and web-proxy telemetry.
- Monitor suspicious mailbox-rule changes and OAuth consent events.
- Preserve privacy by minimizing message-body collection.

**Respond**
- Temporarily restrict or disable the suspected account according to incident-response policy.
- Revoke active sessions and tokens; reset credentials through approved recovery.
- Remove unauthorized forwarding rules and OAuth grants.
- Search for and quarantine related messages.
- Notify affected recipients through a trusted channel.
- Preserve relevant logs and document the timeline.

**Recover**
- Restore access after identity verification.
- Review MFA enrollment and recovery methods.
- Tune detections and communicate lessons learned.

## 12. Limitations

- No public evidence was identified in the reviewed references for a distinct malware family with this exact assigned name.
- The AI-specific relationship-propagation combination is a threat hypothesis.
- The sample dataset is synthetic and intentionally small.
- The demonstration does not validate enterprise-scale performance.
- The rules are illustrative and may produce false positives.

## 13. Conclusion

AI-assisted personalization could make malicious email more contextually convincing, while abuse of established relationships could exploit trust. The strongest defensive approach is layered: identity security, domain authentication, email filtering, relationship-anomaly detection, endpoint correlation, user reporting, and disciplined incident response. The safest practical research demonstration is a metadata-only analyzer over synthetic events, not a functioning worm.

## 14. References

1. MITRE ATT&CK, Phishing (T1566): https://attack.mitre.org/techniques/T1566/
2. MITRE ATT&CK, Spearphishing Link (T1566.002): https://attack.mitre.org/techniques/T1566/002/
3. MITRE ATT&CK, Detection Strategy DET0107: https://attack.mitre.org/detectionstrategies/DET0107/
4. MITRE ATT&CK, Spearphishing Attachment (T1566.001): https://attack.mitre.org/techniques/T1566/001/
5. NIST SP 800-177 Rev. 1, Trustworthy Email: https://doi.org/10.6028/NIST.SP.800-177r1
6. CISA, Phishing guidance: https://www.cisa.gov/sites/default/files/2023-02/phishing-infographic-508c.pdf
