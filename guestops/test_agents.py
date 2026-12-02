import json
import unittest
from unittest.mock import Mock

from guestops.agents import lookup_guest_record, order_reports, process_call


class CallProcessingTests(unittest.TestCase):
    def test_crm_lookup_supplies_tier_and_handles_missing_guest(self):
        result = json.loads(lookup_guest_record("GUEST-001"))
        self.assertTrue(result["found"])
        self.assertEqual(result["record"]["tier"], 3)
        self.assertEqual(result["record"]["name"], "Amelia Hart")
        missing = json.loads(lookup_guest_record("GUEST-005"))
        self.assertFalse(missing["found"])
        self.assertIsNone(missing["record"])

    def test_single_call_handoffs_preserve_stage_results(self):
        call = {"call_id": "C1", "guest_id": "G1", "transcript": "My account is hacked", "waiting_minutes": 5}
        severity = {"severity": "high", "evidence": "hacked", "reason": "Reported compromise", "needs_human_review": True}
        priority = {"tier": 1, "priority": "high", "reason": "Security first", "needs_human_review": False}
        severity_agent = Mock()
        priority_agent = Mock()
        investigation_agent = Mock()
        severity_agent.run.return_value = severity
        priority_agent.run.return_value = priority
        investigation_agent.run.return_value = {"issue_summary": "Suspected compromise", "severity": "routine", "tier": 3}

        report = process_call(call, severity_agent, priority_agent, investigation_agent)

        severity_agent.run.assert_called_once_with({"call": {key: call[key] for key in ("call_id", "guest_id", "transcript")}})
        priority_agent.run.assert_called_once_with({"call": call, "assessment": severity})
        investigation_agent.run.assert_called_once_with({"call": call, "assessment": severity, "priority": priority})
        self.assertEqual(report["severity"], "high")
        self.assertEqual(report["tier"], 1)
        self.assertTrue(report["needs_human_review"])
        self.assertEqual(report["call_id"], "C1")
        self.assertEqual(report["issue_summary"], "Suspected compromise")

    def test_completed_reports_order_security_review_tier_and_wait(self):
        def report(call_id, priority, tier, wait):
            return {"call_id": call_id, "priority": priority, "tier": tier, "waiting_minutes": wait}

        reports = [
            report("routine2", "routine", 2, 20),
            report("high_missing", "high", None, 30),
            report("review_short", "human_review", 3, 2),
            report("routine3b", "routine", 3, 5),
            report("high1", "high", 1, 1),
            report("review_long", "human_review", None, 10),
            report("routine3a", "routine", 3, 5),
            report("routine3long", "routine", 3, 10),
        ]
        ordered = order_reports(reports)
        self.assertEqual([row["call_id"] for row in ordered], [
            "high1", "high_missing", "review_long", "review_short",
            "routine3long", "routine3a", "routine3b", "routine2",
        ])
        self.assertEqual(reports[0]["call_id"], "routine2")
        self.assertEqual(order_reports([]), [])


if __name__ == "__main__":
    unittest.main()
