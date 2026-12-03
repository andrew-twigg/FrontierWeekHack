# Guest Ops

## Scenario

**Exclusive Retail Inc.** is a high-end retailer providing a premium retail experience across its website and app. Customers, known as **Guests**, sign up and sign in to access digital services. Guests who experience access issues call a first-line support service, **Guest Ops**. Additional customer context is held in CRM.

![scenario](images/scenario.drawio.svg)

The Guest describes their issue to a digital live-voice assistant (**out of scope**), which captures their email address, transcribes the issue and puts the Guest on hold. An AI agent summarises the call and retrieves Guest details from a mock Customer Relationship Management (CRM) interface. An investigation agent then analyses the issue using a mocked Microsoft Graph interface for Microsoft Entra External ID, the Customer Identity & Access Management (CIAM) system.

A short report is passed to Guest Ops. Calls are processed and handled in arrival order, without severity- or tier-based prioritisation. The colleague reviews the report, picks up the call and assists the Guest.

### Assumptions

1. Guest identity has been verified at the head of the transcribe process by the digital live-voice assistant. This is __out of scope__ for simplicity.

## Mission

Your mission: **Build an AI agent solution using Microsoft Foundry** to investigate Guests' access issues and prepare useful, evidence-based reports for Guest Ops.

![mission](images/mission.drawio.svg)

You'll build two agents:

1. **Call Summary Agent** — Reads the call transcript, summarises the reported issue and looks up the Guest in mock CRM using their email address. Passes the call summary and Guest details (email, Guest ID and tier) to the investigation agent, preserving important details such as unrecognised sign-ins.
2. **Investigation Agent** — Uses the summary and Guest details to retrieve relevant identity-account information through a mocked Microsoft Graph interface for Entra External ID. Produces a report with Guest details, the issue summary, supporting evidence, likely cause, uncertainty and recommended next steps.

For the hackathon, incoming calls contain a call ID, email address and prewritten transcript. Calls, CRM records and identity data are fictional. The tools are read-only; the solution does not process audio, integrate with live telephony or change Guest accounts.

CRM Guest IDs and Entra user IDs differ. The investigation interface uses the Guest's email to find their Entra sign-in identity. It then uses the resolved Entra user ID for further identity-account lookups.

If CRM returns no match, the Call Summary Agent passes the supplied email and summary onward with Guest ID and tier marked as unknown. Investigation may still proceed if that email resolves to exactly one Entra identity. If either system returns multiple matches, or Entra returns no match, report the lookup failure and recommend manual review; do not guess an identity or select an arbitrary record. Do not perform account-specific investigation without a unique Entra match.

Guest tier is included only as customer context in the handoff and report. It does not affect the investigation or call order.

## The Calls

| Call     | Guest          | Incoming email             | Tier from CRM | Reported issue                                             | Expected investigation                                                                                  |
| -------- | -------------- | -------------------------- | ------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------------- |
| CALL-001 | Amelia Hart    | amelia.hart@example.com    | Tier 3        | Password reset email not received                          | Check relevant account information; distinguish observed facts from possible email-delivery causes      |
| CALL-002 | Daniel Chen    | daniel.chen@example.com    | Tier 1        | Unrecognised sign-in notification                          | Investigate available sign-in evidence; recommend security escalation without claiming a confirmed hack |
| CALL-003 | Priya Shah     | priya.shah@example.com     | Tier 3        | Account locked after failed sign-in attempts               | Investigate account status and available failed-sign-in evidence; recommend safe recovery steps         |
| CALL-004 | Marcus Reed    | marcus.reed@example.com    | Tier 2        | Unable to sign in to the app                               | Investigate identity-account evidence and distinguish app-specific issues from account-wide issues      |
| CALL-005 | Sofia Williams | sofia.williams@example.com | Unknown       | Unable to access her account; no matching CRM record found | Report the missing CRM match and recommend manual review; do not invent Guest details                   |

These are fictional example cases for the demo, not records from live systems.

## Architecture

![architecture](images/architecture.drawio.svg)

## Planned SDK Implementation

Use the factory lab's Foundry SDK pattern for a simple per-call workflow:

```text
Incoming call: call ID + email + transcript
    → Call Summary Agent: summarise and look up Guest in CRM
    → Investigation Agent: analyse identity data through mock Graph tools
    → Report for Guest Ops, in arrival order
```

The CRM tool looks up a Guest by email and returns their Guest ID and tier. Entra identity resolution is separate and uses the incoming email. The investigation tools expose a small, clearly labelled subset of mocked Microsoft Graph responses relevant to the demo cases. They should not imply that Graph provides email-delivery or app diagnostics that are not present in the returned evidence.

Process calls sequentially for the demo and collect the reports in input order. There is no final priority sort. Evaluate summary accuracy, correct Guest lookup, and whether investigation conclusions are grounded in tool results.

[agents.py](agents.py) implements the two-agent workflow. [call_data.json](call_data.json) contains calls in arrival order, email-indexed CRM profiles and separate mock Graph users and sign-in logs. The investigation tools are `resolve_identity`, `check_identity_account` and `get_sign_in_logs`; account-specific tool calls require a unique resolved Entra user ID.

Preview instructions without Azure calls using `python guestops/agents.py --preview`. Use `python guestops/agents.py --run` to create and invoke the two agents with the repository's existing Azure authentication and `.env` configuration. Add `--cleanup` to delete the versions created by that run. The script prints reports in arrival order. Mock tools execute locally in Python; the Foundry portal cannot execute those functions on its own. Live model behaviour still needs evaluation.

## Production Use Case

### Workflow

Guest reports incident through existing process and the incident is created in IT Service Desk Service Now.

Agent workflow trigger options, either:

- ServiceNow integration to get call context, and add details to the ticket,
- Agent chat interface allowing Guest Ops to interact with the agent.

### Failure Point

| #    | Component / Category | Failure Point                                              | User-Facing Symptoms                                                                             |
| :--- | -------------------- | ---------------------------------------------------------- | ------------------------------------------------------------------------------------------------ |
| 1    | CIAM                 | Guest unable to register a new account                     | Guest reports the sign-up process failing, hanging, or erroring out partway through.             |
| 2    | CIAM                 | Guest unable to sign in to existing account                | Guest with an existing account cannot log in, reported as 'I can't log into the app.'            |
| 3    | CIAM                 | Password reset email not received or link not working      | Guest requests a password reset and does not receive the email, or the reset link errors out.    |
| 4    | CIAM                 | Guest repeatedly logged out / session expiring too quickly | Guest reports being logged out of the app unexpectedly and frequently, disrupting their session. |
| 5    | CIAM                 | MFA/OTP code not received                                  | Guest does not receive the one-time passcode required to complete sign-in or registration.       |
| 6    | CIAM                 | Guest account locked after failed login attempts           | Guest is locked out after multiple incorrect password attempts and cannot self-unlock.           |

### Next Steps

1. Setup solution repo.
2. Infrastructure.
3. Create a workflow agent using MAF workflow hosted as a Hosted Agent.
4. Scaffold agents with mocks.
5. Build interface into the Entra CIAM (Graph API?).
6. Add tools to agent for CIAM diagnostics.
7. Expose the workflow agent (how? Do we need a custom UI?)

## References

[icons](https://icon-sets.iconify.design/fluent/?suffixes=24+Regular)