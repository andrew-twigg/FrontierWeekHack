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

### Define Roles within the Workflow

Fill out this for each agent in the workflow.

| Design Element         | Workflow Agent A | Workflow Agent B |
| ---------------------- | ---------------- | ---------------- |
| Primary responsibility |                  |                  |
| Primary input          |                  |                  |
| Core decision          |                  |                  |
| Useful grounding       |                  |                  |
| Expected output        |                  |                  |

