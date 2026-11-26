# 3–5 Minute Video Walkthrough Script

**Recording note:** Record only your own screen and the local synthetic demo. Do not show private inboxes, credentials, tokens, or other people's data.

## 0:00–0:30 — Introduction
"Hello, I am Surya Singh Chauhan. My Task 3 research topic is AI Email-Relationship Propagation Worm. I am treating this as a conceptual threat model because I have not found authoritative evidence for a distinct malware family with this exact name."

## 0:30–1:15 — Concept
"The concept combines abuse of trusted email relationships with the possibility of AI-assisted message personalization. The risk is that a message from a familiar identity may appear more credible. This is related to documented phishing and spearphishing techniques, but the assigned AI relationship-propagation combination is hypothetical."

## 1:15–2:00 — Architecture and attack-chain
"At a high level, defenders should examine identity events, sender-recipient relationships, email metadata, and endpoint activity. MITRE ATT&CK documents phishing, spearphishing links, and spearphishing attachments. My report maps the scenario to these documented behaviors without claiming the hypothetical topic is a named ATT&CK technique."

## 2:00–3:15 — Safe demonstration
"Here is the repository. The Python script reads a synthetic CSV file. It calculates sender volume, unique recipients, and first-seen sender-recipient relationships. It does not connect to an email account, send messages, or spread anything."

Run:
```bash
python scripts/analyze_relationships.py --input data/synthetic_email_events.csv
python -m unittest discover -s tests -v
```

## 3:15–4:15 — Detection and mitigation
"Useful defensive signals include sudden outbound volume changes, unusual new recipients, suspicious mailbox rules, and identity anomalies. Recommended controls include MFA, SPF, DKIM, DMARC, URL and attachment protection, and correlation with endpoint logs."

## 4:15–4:40 — Conclusion
"My key conclusion is that AI can change message quality, but layered identity and behavior-based controls remain important. This repository is a safe research demonstration using synthetic data only. Thank you."
