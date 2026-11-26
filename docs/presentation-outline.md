# Presentation Outline (5 slides)

## Slide 1 — Topic and scope
**AI Email-Relationship Propagation Worm**  
Conceptual threat research and defensive detection.  
State clearly: assigned conceptual topic; not a verified malware-family name.

## Slide 2 — Why it matters
- Email trust relationships can make unexpected messages seem familiar.
- AI may make text more contextually convincing.
- Sender identity, message content, and recipient behavior need combined analysis.

## Slide 3 — Conceptual architecture
Show identity, relationship graph, message telemetry, endpoint telemetry, detection, and response. Use the diagram in `architecture-and-threat-model.md`.

## Slide 4 — Detection and defense
- First-seen sender-recipient edges
- Sudden sender-volume or recipient-fan-out changes
- Authentication and mailbox-rule anomalies
- SPF, DKIM, DMARC, MFA, URL/attachment controls
- Correlation and analyst validation

## Slide 5 — Demonstration and conclusion
- Run the offline analyzer on synthetic events.
- Show output and unit-test results.
- Emphasize that no real mail is sent or accessed.
- Conclude with layered identity, email, and endpoint defenses.
