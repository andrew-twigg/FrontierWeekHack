# Microsoft Foundry Hosted Agents with Microsoft Agent Framework (MAF)

## 1. Agent Types & Deployment Models

Inside **Foundry Agent Service**, there are two managed agent types: **Prompt Agents** and **Hosted Agents**. **Self-Hosting** is a separate deployment option where you run your own compute and call Foundry's Responses API for models and tools.

| Dimension                        | Prompt Agent                                    | Foundry Hosted Agent                                                   | Self-Hosted (ACA / AKS / Functions)                                  |
| :------------------------------- | :---------------------------------------------- | :--------------------------------------------------------------------- | :------------------------------------------------------------------- |
| **How it is built**              | Declarative config (instructions, model, tools) | Custom code & framework (MAF, LangGraph, etc.) packaged as a container | Custom code & framework running on your own infrastructure           |
| **Orchestration owner**          | Foundry managed runtime                         | Your code (graph workflows, branching, middleware)                     | Your code                                                            |
| **Compute & scaling**            | Fully managed; no runtime code                  | Foundry-managed VM-isolated sandboxes, autoscaled                      | Self-managed                                                         |
| **Shows up in Foundry Portal?**  | Yes                                             | Yes (versioned agent, traces, evaluations)                             | No (unless registered as a Custom Registered Agent in Control Plane) |
| **Foundry Playground support?**  | Yes                                             | Yes                                                                    | No (use `azd ai agent run` + local Agent Inspector on port `8087`)   |
| **Built-in publishing channels** | Teams, M365 Copilot, Entra Agent Registry       | Teams, M365 Copilot, Entra Agent Registry                              | None out of the box                                                  |
| **MAF Harness supported?**       | N/A                                             | Yes (`create_harness_agent` / `HarnessAgent`)                          | Yes                                                                  |

*   **When to choose Hosted over Prompt:** Use a Hosted Agent when you need MAF workflow orchestration (deterministic steps, branching, parallel fan-out/fan-in, human-in-the-loop checkpoints), custom Python/.NET packages, or custom middleware, while still letting Foundry manage the endpoint, scaling, Entra Agent Identity, and observability.
*   **MAF Harness:** Deployment-agnostic; runs inside a Foundry Hosted Agent (via `AgentHost`) or self-hosted by swapping only the hosting wrapper and state backend.

---

## 2. Hosted Agent Protocols & Interfaces

Foundry exposes a dedicated, Entra-authenticated endpoint and routes traffic to your container based on the protocol(s) your container implements. A single Hosted Agent can expose multiple protocols simultaneously.

| Protocol                    | Container Route      | Best For                                                                       | What the Platform Handles                                                                                                       |
| :-------------------------- | :------------------- | :----------------------------------------------------------------------------- | :------------------------------------------------------------------------------------------------------------------------------ |
| **Responses** *(Default)*   | `/responses`         | Conversational agents, RAG/tool Q&A, Teams/M365, A2A                           | Conversation history (`conversation_id`), OpenAI-compatible SSE streaming, background mode, evaluations, Teams/M365 translation |
| **Invocations**             | `/invocations`       | Arbitrary JSON payloads, webhooks, batch processing, **AG-UI** custom SSE      | Auth, routing, and session provisioning only (payload, streaming, and state are yours)                                          |
| **Invocations (WebSocket)** | `/invocations_ws`    | Real-time voice agents (Voice Live, Pipecat, LiveKit), bidirectional streaming | Authenticates `wss://` upgrade and proxies frames straight through                                                              |
| **Activity (Native)**       | `/activity/messages` | Custom Teams/M365 bots needing native Adaptive Card actions or channel events  | Routes channel activities to Microsoft 365 Agents SDK handlers                                                                  |

---

## 3. Exposing the Agent (UI & Channels)

A `Responses`-based Hosted Agent supports both custom UIs and native Microsoft 365 channels without changing the MAF workflow code:

*   **Custom Chat UI (Responses API):** Call the managed endpoint directly using any OpenAI-compatible SDK (JS/TS, C#, Python) or HTTP/SSE:
    ```text
    {project_endpoint}/agents/{name}/endpoint/protocols/openai/responses
    ```
    Foundry manages `conversation_id` persistence and standard streaming events (`response.created`, `response.output_text.delta`, `response.completed`).
*   **Teams & Microsoft 365 Copilot (Zero UI Code):** Use **Publish → Teams and Microsoft Copilot** in the Foundry portal. Foundry enables an Activity channel endpoint that translates channel messages into `/responses` calls, generates the Teams app manifest, and supports scoping to **Just you** (immediate testing) or **People in your organization** (admin approval).

---

## 4. Delegated Authentication (On-Behalf-Of) for IT Service Desk

To ensure backend systems (e.g., customer records, ITSM) enforce the signed-in Entra Workforce staff member's permissions rather than granting broad app-only access to the agent:

| Approach                                                       | Best For                                                      | Who Handles OBO & Tokens                                          | Works with Teams / M365 Copilot?         |
| :------------------------------------------------------------- | :------------------------------------------------------------ | :---------------------------------------------------------------- | :--------------------------------------- |
| **1. Foundry-managed tool delegation** *(Recommended default)* | Backend APIs exposed via MCP servers or Foundry Toolbox tools | Foundry Agent Service (tokens never enter your container)         | Yes, natively                            |
| **2. Application-managed token forwarding**                    | Custom MAF code calling internal APIs directly                | Your custom middle-tier backend (MSAL OBO + `x-client-*` headers) | No (requires custom middle-tier backend) |

### Option 1: Foundry-Managed Tool Delegation
Expose backend systems behind an MCP server or Foundry tool connection and configure delegated auth on the project connection:
*   **`AgentOnBehalfOfUser` (Preview):** Uses Entra Agent ID so downstream tokens carry both the user (subject) and agent (actor). Enforces the intersection of user and agent permissions and preserves actor/subject auditability. Requires `AgentBlueprint` endpoint authorization and admin-consented inheritable permissions.
*   **`UserEntraToken`:** Reuses the incoming Entra user context where `AgentBlueprint` is not yet supported.
*   **`OAuth2`:** Prompts the user for an in-conversation OAuth sign-in for separate OAuth apps.

### Option 2: Application-Managed OBO Forwarding
For custom web apps where MAF code calls downstream APIs directly (requires hosted agent container protocol `2.0.0`):
1.  **Middle-tier OBO:** Your backend authenticates the Entra Workforce user and performs an MSAL OBO exchange for the downstream API token.
2.  **Three-header request to Foundry:**
    *   `Authorization: Bearer <foundry_workload_token>` — authenticates your backend to Foundry (stripped before reaching the container).
    *   `x-client-<service>-access-token: <delegated_token>` — forwarded into your container (read via `ResponseContext.client_headers`).
    *   `x-ms-user-identity: <user_entra_oid>` — enables per-user conversation isolation in Foundry (requires assigning the custom `Microsoft.CognitiveServices/accounts/AIServices/agents/endpoints/UserIdentityImpersonation/action` permission to the backend workload identity).
3.  **Downstream call:** Your MAF tool reads the `x-client-*` header and sends it as `Authorization: Bearer` to the backend API. Your backend owns consent, acquisition, and token expiration.

### Security Guardrails
*   **Fail closed (no silent fallback):** If a delegated token is missing, expired, or rejected, return an error—never fall back to the agent's own managed/application identity.
*   **Align auth with UI choice:** Choose **Option 1 (MCP/Toolbox)** if you plan to publish to Teams or M365 Copilot.
*   **Least-privilege scopes:** Constrain the delegated scopes granted to the agent/blueprint (e.g., read-only on customer records) even when high-privilege staff use the agent.

## 5. Entra External ID (CIAM) Integration

There is **no native, out-of-the-box Foundry connector or tool** for **Microsoft Entra External ID (CIAM)**. Foundry's built-in identity plumbing (**Entra Agent ID** and `AgentOnBehalfOfUser`) is designed for **Entra Workforce** tenants.

Integration depends on the direction of access:

### 1. Workforce Staff Reading/Managing Customer Accounts in External ID
Because IT service desk staff sit in a **Workforce tenant** and customer accounts live in a separate **External ID tenant**, integrate via **Microsoft Graph API** wrapped in a custom **MCP server** or MAF tool. A Workforce delegated token cannot directly call Graph in an External ID tenant, so use one of two patterns:

*   **Authorized MCP/API Broker *(Most Common)*:** Staff authenticate to the MCP server using their Workforce token (via Foundry delegated auth). The MCP server validates the staff member's Workforce roles/groups and logs the actor, then calls Microsoft Graph in the External ID tenant using a tightly scoped, least-privilege app registration registered in that External ID tenant (e.g., `User.Read.All`, `UserAuthenticationMethod.Read.All`).
*   **Delegated Cross-Tenant Admin:** Invite service desk staff as B2B guests into the External ID tenant with scoped roles (e.g., Helpdesk Administrator) so they can obtain delegated tokens directly against that tenant (adds guest-lifecycle management overhead).

### 2. Authenticating External (Customer) Users to a Foundry Agent
Foundry's native endpoints expect a Workforce Entra token (`https://ai.azure.com/.default`). To support customer-facing scenarios, place a **middle-tier backend or Azure API Management (APIM)** in front of Foundry:

*   The web app signs the customer in with Entra External ID and validates their token.
*   The backend calls Foundry using its own Workforce workload identity, passing the customer's External ID OBO token (or pre-fetched customer data) to downstream resource APIs.
*   For remote MCP servers secured by Entra External ID, use an **APIM OAuth front-door pattern** to supply the required RFC 9728 / RFC 8414 metadata shims (since Entra External ID does not natively support Dynamic Client Registration or CIBA).
