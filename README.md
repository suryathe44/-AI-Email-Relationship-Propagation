# AI Email-Relationship Propagation Worm — Defensive Research

**Intern:** Surya Singh Chauhan  
**Internship milestone:** Task 3 — Malware Research  
**Topic:** AI Email-Relationship Propagation Worm  
**Research type:** Conceptual threat research + defensive detection  
**Status:** Research prototype; no malware or live email automation

## Important scope statement

This repository studies a **hypothetical malware concept** in which an attacker abuses a compromised email identity and the victim's existing communication relationships to make malicious messages appear contextually relevant. AI may be used by an adversary to generate or adapt message text, but this repository does not implement that capability.

There is no evidence presented here that a distinct, named "AI Email-Relationship Propagation Worm" is a standardized real-world malware family. The topic is therefore treated as a **conceptual variant**, grounded in documented phishing, spearphishing, account compromise, and email-security techniques.

This project is strictly defensive:
- No code sends email, accesses an inbox, harvests contacts, or spreads.
- No payloads, credential collection, persistence, or exploit code are included.
- The demonstration uses a small synthetic CSV dataset and reports suspicious relationship patterns.
- All sample identities and domains are fictional (`example.test`).

## Research question

How could AI-assisted message personalization combined with abuse of an existing email relationship graph increase the credibility and reach of email-borne threats, and how can defenders detect abnormal relationship patterns without inspecting private message content?

## Repository map

```text
.
├── README.md
├── docs/
│   ├── research-report.md
│   ├── architecture-and-threat-model.md
│   ├── attack-chain-and-mitre-mapping.md
│   ├── detection-and-mitigation.md
│   ├── presentation-outline.md
│   └── video-walkthrough-script.md
├── data/
│   └── synthetic_email_events.csv
├── scripts/
│   └── analyze_relationships.py
├── detections/
│   ├── suspicious_email_relationships.yar
│   └── suspicious_email_burst.sigma.yml
└── tests/
    └── test_analyzer.py
```

## Run the safe demonstration

Requires Python 3.9+; the demonstration uses only the Python standard library.

```bash
python scripts/analyze_relationships.py --input data/synthetic_email_events.csv
python -m unittest discover -s tests -v
```

The analyzer reads **synthetic event metadata only**. It counts recipient fan-out, first-seen sender-recipient relationships, and unusual bursts. It does not connect to an email service or process real mailboxes.

## Main findings

1. A compromised trusted account can make malicious messages appear more credible than messages from an unknown sender.
2. AI-generated wording may reduce obvious language-quality warning signs; language quality alone is not a reliable detection signal.
3. Relationship and volume anomalies can provide useful defensive signals while minimizing access to message content.
4. Detection should correlate email telemetry with identity, endpoint, URL, and user-report signals.
5. SPF, DKIM, and DMARC help authenticate sending domains, but do not by themselves prove that a message from a compromised legitimate account is safe.

## Limitations

- The named topic is conceptual, not a verified malware family.
- Synthetic data cannot establish real-world prevalence or detection accuracy.
- Thresholds in the demonstration are illustrative and must be tuned to an organization's baseline.
- The YARA and Sigma examples are starting points and require validation against the actual email gateway/log schema.

## Ethical use

Use only synthetic data or logs you are authorized to analyze. Do not test by sending unsolicited messages, accessing other people's accounts, or deploying malware. Follow your internship's rules and applicable law.

## References

- MITRE ATT&CK, Phishing (T1566): https://attack.mitre.org/techniques/T1566/
- MITRE ATT&CK, Spearphishing Link (T1566.002): https://attack.mitre.org/techniques/T1566/002/
- MITRE ATT&CK, Detection Strategy DET0107: https://attack.mitre.org/detectionstrategies/DET0107/
- MITRE ATT&CK, Spearphishing Attachment (T1566.001): https://attack.mitre.org/techniques/T1566/001/
- NIST SP 800-177 Rev. 1, Trustworthy Email: https://doi.org/10.6028/NIST.SP.800-177r1
- CISA, Phishing guidance infographic: https://www.cisa.gov/sites/default/files/2023-02/phishing-infographic-508c.pdf

---
**Prepared as a safe academic research starter. Add your own reading notes, verified observations, and internship-specific details before final submission.**
