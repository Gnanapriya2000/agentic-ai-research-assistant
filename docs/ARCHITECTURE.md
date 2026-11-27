# Architecture

## System Boundary

Nexus Research AI is designed as a FastAPI application that coordinates research workflows and external capabilities. The initial implementation is not yet agentic: it currently contains a health endpoint only.

## Target Layers

```text
API
  -> Application services
  -> Workflow orchestration
  -> Agent results
  -> Tools and retrieval
  -> Databases and external providers
```

## Core State

The system will separate:

- User and research session identity
- Requested task and plan
- Retrieved evidence
- Agent task status
- Verified findings
- Source metadata
- Generated artifacts
- Audit and cost information

## Agent Boundaries

The first full agentic implementation will use a supervisor, planner and specialized workers only where separate responsibilities add reliability or auditability. Deterministic operations remain workflow nodes.

Verification is a separate evidence-checking stage and must not simply accept another agent's answer.
