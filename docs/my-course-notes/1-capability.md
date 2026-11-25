# Capability

|Primary Environment|Core Capability|
|:--|--|
|Agent Builder in Microsoft 365 Copilot|No-code AI agent grounded in org content.|
|Microsoft Copilot Studio|Automate processes, connect business systems, and deploy agents across an org using low-code tools.|
|Microsoft Foundry|Design custom, secure, production-grade agent systems with greater control and scalability.|

## Microsoft Foundry

Microsoft Foundry supports the creation of solutions that use a __selected model strategy__ and coordinate __multiple agents__ to complete broader tasks.

## Production as the Target State

Supporting dependable execution within secure, scalable workflows that can operate across the business.

- Model choice aligned with solution requirements
- Coordinated responsibilities across multiple agents
- Secure workflows suitable for organisational use
- Scalable operation under production conditions

## From Idea to Production

Production readiness requires a progression from defining the need to establishing a secure and scalable operating design.

1. __Define the need__: Clarify the business objective, required agent responsibilities, and expected operational reach.
2. __Select the development level__: Determine whether the solution requires no-code content grounding, low-code automation, or full engineering control.
3. __Design the agent architecture__: Choose suitable models and determine whether multiple cooperating agents are needed.
4. __Build secure workflows__: Establish how agents execute tasks and interact with organisational processes and systems.
5. __Prepare for scale__: Move beyond prototype assumptions and design for sustained production use across the business.

## A Layered Platform Strategy

Microsoft Copilot Studio and microsoft Foundry can serve as complementary roles within one agent architecture.

The heavy-lifting AI backend done in Microsoft Foundry (custom fine-tuned models, complex multi-step document RAG, strict evaluation pipelines, or custom Python/.NET agent logic), and then expose it through Copilot Studio—either as a connected Foundry agent or via a custom connector/MCP server.

Your engineering team controls the models, guardrails, and data pipelines in Azure, while Copilot Studio handles the employee-facing UI in Teams/M365 and triggers downstream business workflows.

### Copilot Studio as the Front Door

Copilot Studio can provide the accessible interaction and automation layer through which teams engage with an agent solution.

Microsoft Copilot Studio is a low-code SaaS platform (built on Power Platform and Dataverse) for designing, orchestrating, and publishing AI agents without having to build the front-end UI, authentication, or channel plumbing from scratch.

- __Interaction later (the front end)__: Provides a one-click publishing to Microsoft Teams, M365 Copilot Chat, public/internal websites, WhatsApp, and custom apps, complete with Adaptive Cards and live-agent handoff.
- __Automation layer (the plumbing)__: It plugs directly into the Power Platform ecosystem, giving your agent access to over a thousand prebuilt connectors (SharePoint, ServiceNow, Salesforce, SAP, SQL), Power Automate flows, MCP servers, and event-driven triggers (e.g., wake up and act when an email arrives or a Dataverse row changes).

### Microsoft Foundry as the Engine

Microsoft Foundry can power the underlying engineering capabilities, including model selection, agent orchestration, and secure production workflows.

- __Model flexibility__: Select models according to the requirements and constraints of the intended solution.
- __Multi-Agent Orchestration__: Coordinate specialised agents so they can work together within a broader process.
- __Secure Workflows__: Design production-grade execution that reflects organisational security needs.
- __Scalable Operations__: Build solutions capable of extending beyond experimentation into sustained business use.
