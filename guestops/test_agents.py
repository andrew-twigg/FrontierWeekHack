import json
import unittest
from unittest.mock import Mock, patch

from guestops.agents import lookup_guest_record, resolve_identity, check_identity_account, process_call, run_demo


class CallProcessingTests(unittest.TestCase):
    def test_email_lookup_and_distinct_entra_identity(self):
        result = json.loads(lookup_guest_record(" AMELIA.HART@example.com "))
        self.assertEqual(result["record"]["tier"], 3)
        resolved = json.loads(resolve_identity("amelia.hart@example.com"))
        self.assertNotEqual(resolved["user_id"], result["record"]["guest_id"])
        user = json.loads(check_identity_account(resolved["user_id"]))["user"]
        self.assertIsNone(user["mail"])
        self.assertEqual(json.loads(lookup_guest_record("sofia.williams@example.com"))["status"], "not_found")
        self.assertEqual(json.loads(resolve_identity("sofia.williams@example.com"))["status"], "found")
        self.assertEqual(json.loads(resolve_identity("missing@example.com"))["status"], "not_found")

    def test_ambiguous_matches_do_not_select_a_record(self):
        from guestops.agents import load_demo_data
        data = load_demo_data()
        data["crm"].append(dict(data["crm"][0]))
        data["graph"]["users"].append(dict(data["graph"]["users"][0]))
        with patch("guestops.agents.load_demo_data", return_value=data):
            crm = json.loads(lookup_guest_record("amelia.hart@example.com"))
            identity = json.loads(resolve_identity("amelia.hart@example.com"))
        self.assertEqual(crm["status"], "ambiguous")
        self.assertIsNone(crm["record"])
        self.assertEqual(identity["status"], "ambiguous")
        self.assertIsNone(identity["user_id"])

    def test_summary_handoff_preserves_email_and_missing_crm_details(self):
        call = {"call_id": "C1", "email": "sofia.williams@example.com", "transcript": "Cannot sign in"}
        handoff = {"summary": "Cannot sign in", "guest": {"email": "wrong@example.com", "guest_id": None, "tier": None},
                   "crm_status": "not_found", "uncertainty": ["No CRM match"], "needs_human_review": True}
        summary_agent = Mock()
        investigation_agent = Mock()
        summary_agent.run.return_value = handoff
        investigation_agent.run.return_value = {"issue_summary": "Access issue", "uncertainty": ["No sign-in logs"]}
        report = process_call(call, summary_agent, investigation_agent)
        summary_agent.run.assert_called_once_with({"call": call})
        investigation_agent.run.assert_called_once_with({
            "call": {"call_id": "C1", "email": call["email"]}, "handoff": handoff,
        })
        self.assertEqual(report["guest"]["email"], call["email"])
        self.assertIsNone(report["guest"]["guest_id"])
        self.assertTrue(report["needs_human_review"])
        self.assertEqual(report["uncertainty"], ["No CRM match", "No sign-in logs"])

    def test_demo_preserves_arrival_order(self):
        calls = [{"call_id": "C2"}, {"call_id": "C1"}]
        with patch("guestops.agents.load_demo_data", return_value={"calls": calls}), \
             patch("guestops.agents.CallSummaryAgent") as summary, \
             patch("guestops.agents.InvestigationAgent") as investigation, \
             patch("guestops.agents.process_call", side_effect=lambda call, *_: call):
            report = run_demo()
        self.assertEqual(report["reports"], calls)
        summary.return_value.close.assert_called_once()
        investigation.return_value.close.assert_called_once()


if __name__ == "__main__":
    unittest.main()
