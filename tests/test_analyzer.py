import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
from analyze_relationships import analyze


class AnalyzerTests(unittest.TestCase):
    def test_flags_high_fanout_sender(self):
        rows = [
            {"sender": "a@example.test", "recipient": f"r{i}@example.test",
             "external": "false", "url_present": "false", "attachment_present": "false"}
            for i in range(6)
        ]
        result = analyze(rows, min_recipients=5, min_messages=6)
        self.assertEqual(len(result), 1)
        self.assertEqual(result[0]["unique_recipients"], 6)

    def test_does_not_flag_small_sender(self):
        rows = [
            {"sender": "a@example.test", "recipient": "b@example.test",
             "external": "false", "url_present": "false", "attachment_present": "false"}
        ]
        self.assertEqual(analyze(rows), [])

    def test_repeated_edge_counts_unique_recipient_once(self):
        base = {"sender": "a@example.test", "recipient": "b@example.test",
                "external": "false", "url_present": "false", "attachment_present": "false"}
        result = analyze([base, base, base], min_recipients=1, min_messages=3)
        self.assertEqual(result[0]["unique_recipients"], 1)
        self.assertEqual(result[0]["first_seen_edges"], 1)


if __name__ == "__main__":
    unittest.main()
