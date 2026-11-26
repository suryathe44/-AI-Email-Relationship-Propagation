#!/usr/bin/env python3
"""Offline analyzer for synthetic/authorized email event metadata.

This script does not connect to email services, send messages, inspect inboxes,
or access contact lists. It reads a CSV file and reports simple anomalies.
"""
import argparse
import csv
from collections import Counter, defaultdict
from pathlib import Path


def analyze(rows, min_recipients=5, min_messages=6):
    sender_counts = Counter()
    sender_recipients = defaultdict(set)
    edges = set()
    first_seen = Counter()
    external_counts = Counter()
    url_counts = Counter()
    attachment_counts = Counter()

    for row in rows:
        sender = row["sender"].strip().lower()
        recipient = row["recipient"].strip().lower()
        if not sender or not recipient:
            continue
        sender_counts[sender] += 1
        edge = (sender, recipient)
        if edge not in edges:
            first_seen[sender] += 1
            edges.add(edge)
        sender_recipients[sender].add(recipient)
        external_counts[sender] += row.get("external", "").lower() == "true"
        url_counts[sender] += row.get("url_present", "").lower() == "true"
        attachment_counts[sender] += row.get("attachment_present", "").lower() == "true"

    results = []
    for sender in sorted(sender_counts):
        recipients = len(sender_recipients[sender])
        messages = sender_counts[sender]
        reasons = []
        if recipients >= min_recipients:
            reasons.append(f"recipient_fanout>={min_recipients}")
        if messages >= min_messages:
            reasons.append(f"message_volume>={min_messages}")
        if reasons:
            results.append({
                "sender": sender,
                "messages": messages,
                "unique_recipients": recipients,
                "first_seen_edges": first_seen[sender],
                "external_events": external_counts[sender],
                "url_events": url_counts[sender],
                "attachment_events": attachment_counts[sender],
                "reasons": reasons,
            })
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", required=True, help="CSV of synthetic or authorized metadata")
    parser.add_argument("--min-recipients", type=int, default=5)
    parser.add_argument("--min-messages", type=int, default=6)
    args = parser.parse_args()

    path = Path(args.input)
    with path.open(newline="", encoding="utf-8") as handle:
        rows = list(csv.DictReader(handle))

    print("SAFE OFFLINE EMAIL-RELATIONSHIP ANALYSIS")
    print(f"Input rows: {len(rows)}")
    print("No email accounts contacted; no messages sent.")
    findings = analyze(rows, args.min_recipients, args.min_messages)
    if not findings:
        print("No senders crossed the illustrative thresholds.")
        return

    for item in findings:
        print(f"\n[REVIEW] {item['sender']}")
        for key in ("messages", "unique_recipients", "first_seen_edges",
                    "external_events", "url_events", "attachment_events"):
            print(f"  {key}: {item[key]}")
        print("  reasons: " + ", ".join(item["reasons"]))
    print("\nNOTE: Threshold alerts are leads for human review, not proof of compromise.")


if __name__ == "__main__":
    main()
