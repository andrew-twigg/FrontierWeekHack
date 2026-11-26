# Foundry Introduction

Unified PaaS for enterprise AI ops, model builders, and app developmnent. Provides production-grade infrastructure with friendly interfaces to allow devs to focus on building rather than managing infrastructure.

Foundry supports:

- Enterprise AI operations
- Model builders
- Application development

Why it matters:

- Production-grade infrastructure
- Developer-friendly interfaces
- Focus on AI development

Foundry unifies agents, models and tools under a single management grouping with built in enterprise readiness capabilities including tracing, monitoring, evaluations, and customisable enterprise setup configurations. The platform provides streamlined management through unified Role-based access control (RBAC), networking, and policies, under one Azure resource provider namespace.

Foundry consolidates several previous AI services and tools into a single unified platform.

## Foundry Agents

A Microsoft Foundry agent is a persistent, stateful AI assistant backed by a large language model and configured for a defined purpose.

- __Beyond a single model call__: An agent can maintain a conversation thread, preserve context across turns, and invoke tools autonomously.
- __Project-level management__: Agents persist between runs and appear as managed resources with a Foundry project. They van be versioned, shared, reused, and grounded in organisational data, suporting repeatable development and governance.
- __Behavioral Configuration__: An agent's model acts as it reasoning engine, while instructions establish its role, constraints, and expected behvior.

## Assembling an Agent

1. __Select the model__: Choose a model available to the project that supports the features required by the agent, including tool use when applicable.
2. __Define instructions__: Establish the agent's purpose, responsibilities, operating boundries, and expected response behavior.
3. __Attach tools__: Add capabilities such as web search, code interpretation, data connections, custom APIs, or protocol-based services.
4. __Ground the agent__: Connect authoritative organisational knowledge so outputs reflect current and task-relevant information rather than model memory alone.
5. __Configure memory__: Create memory stores when continuity across sessions, devices, or workflows is required.

## Tool and Knowledge Connection Options

Foundry supports managed, public, organisational, and custom integrations for extending agent capabilities.

| Connection Type          | Purpose                                                          | Typical Use                               |
| ------------------------ | ---------------------------------------------------------------- | ----------------------------------------- |
| Built-in tools           | Provide ready-to-use capabilities with established configuration | Web search or code interpretation         |
| Data connections         | Ground tasks in enterprise or application data                   | Azure Cosmos DB or MongoDB                |
| Foundry IQ               | Connect agents to organized enterprise knowledge                 | Retrieving relevant internal information  |
| Model Context Protocol   | Expose external capabilities through local or remote MCP servers | Connecting specialized services and tools |
| Custom APIs              | Integrate proprietary business functions                         | Calling an internal operational service   |
| A2A or OpenAPI endpoints | Support interoperable service and agent communication            | Coordinating external systems or agents   |

> A tool converts an agent from a model-only reasoning system into an application capable of retrieving evidence, performing actions, and interacting with external systems.

## Prompt Agents and Multi-Agent Workflows

A __prompt agent__ is configured with a model, instructions, and tools; Foundry manages its runtime. A __hosted agent__ contains your own agent code and dependencies, which Foundry runs for you. Hosting an agent does not mean you must build or maintain the underlying hosting infrastructure yourself.

A prompt agent can delegate to other agents without a workflow designer by using the __Agent-to-Agent (A2A) tool__. Even when both agents are in Foundry, they are independently managed agents: A2A provides the connection between their endpoints. The target must expose an A2A-compatible endpoint, and the connection needs appropriate authentication and permissions. The orchestrating agent's model decides when to delegate, so this is flexible but does not guarantee a prescribed sequence. The older Foundry classic __Connected Agents__ feature is not available in the newer Agent Service; A2A is a documented alternative.

When the process needs explicit control over execution order, branching, retries, or other orchestration logic, you can use __Microsoft Agent Framework__ in an application or hosted agent. Alternatively, __Azure Logic Apps__ provides a managed, visual approach to process orchestration. Both introduce a separate orchestration component, even if the underlying hosting is managed.

| Capability | Managed prompt agent | Agent Framework in an app or hosted agent |
| --- | --- | --- |
| Agent runtime managed for you | Yes | You own the agent code and dependencies; hosting depends on where you deploy it |
| Delegate to another agent | Yes, via A2A | Yes, through framework orchestration or integrations |
| Explicit, programmable workflow | Not the same general-purpose orchestration model | Yes |
| No orchestration application to build or deploy | Yes, for supported agent and tool interactions | No |

Foundry also offers a managed __Microsoft Copilot harness__ for prompt agents, currently in preview, for supported multi-step tool, skill, file, and command workflows. It does not require you to deploy the harness, but it should not be assumed to replace custom Agent Framework orchestration.

> __Course note:__ The Foundry visual workflow designer and declarative workflows are scheduled to retire on **1 December 2026**. Microsoft recommends Agent Framework for new workflows. This does not retire prompt agents or code-based orchestration. The retirement leaves a less direct path for an explicitly defined, multi-agent workflow that is fully managed within the prompt-agent experience.

Sources: [Foundry agent types](https://learn.microsoft.com/azure/foundry/agents/overview), [A2A tool](https://learn.microsoft.com/azure/foundry/agents/how-to/tools/agent-to-agent), [Copilot harness](https://learn.microsoft.com/azure/foundry/agents/how-to/use-tools-skills-copilot-harness), and [workflow migration guide](https://learn.microsoft.com/azure/foundry/agents/concepts/workflow#migration-guide).

## Managed Long-Term Memory

Supports continuity beyond a single conversation or execution.

### Continuity Across Interactions

To enable more consistent and personalised agent behavior, managed memory stores can retain __user preferences, conversation history, and workflow context__ across sessions and devices.

### Knowledge vs Memory

Effective agent design determines which information should persist and which should be retrieved from maintained enterprise sources.

- Memory preserves interaction-specific context.
- Knowledge source supplies authoritative domain information.

## Design Approach

Follow separation of responsibilities approach by splitting workflow to avoid one oversized prompt that attempts to perform every task. Each agent should receive focused instructions, appropriate tools, and a narrower decision boundary.

### Define Roles within the Workflow

Fill out this for each agent in the workflow.

| Design Element         | Workflow Agent A | Workflow Agent B |
| ---------------------- | ---------------- | ---------------- |
| Primary responsibility |                  |                  |
| Primary input          |                  |                  |
| Core decision          |                  |                  |
| Useful grounding       |                  |                  |
| Expected output        |                  |                  |

