# 📘 AgentCore Backend — Strands Agent on Bedrock AgentCore

This repository contains the AI agent backend for the **AI-Powered Restaurant Booking Capstone**. It deploys a conversational Strands agent to Amazon Bedrock AgentCore with memory and tool capabilities.

This project is used across two parts of the capstone:
- **Part 1:** Deploy the baseline agent as-is
- **Part 2:** Extend the agent with custom tools for restaurant operations

---

## 🎯 Purpose

This agent serves as the AI brain of the restaurant booking application. It:

- Receives prompts from the business logic backend (via AgentCore invocation)
- Uses Amazon Nova Pro as the foundation model
- Maintains long-term memory per user (preferences, facts, session summaries)
- Uses tools to perform actions beyond text generation

---

## 🧱 Architecture

```text
Business Logic Backend (Lambda)
  → Bedrock AgentCore Runtime (invoke)
    → labagent.py (entrypoint)
      → Strands Agent
        → Amazon Nova Pro (LLM via Bedrock)
        → Tools (built-in + custom)
        → AgentCore Memory
          → /users/{actorId}/preferences/
          → /users/{actorId}/facts/
          → /summaries/{actorId}/{sessionId}/
```

---

## 📦 Project Structure

```
.
├── labagent.py              # AgentCore entrypoint — receives invocations
├── app/
│   ├── __init__.py
│   ├── agent.py             # Agent creation — model, tools, memory, system prompt
│   ├── config.py            # Model configuration (Amazon Nova Pro)
│   └── tools/
│       └── __init__.py      # Custom tools (extend in Part 2)
├── requirements.txt         # Python dependencies
└── README.md
```

---

## 🧩 Component Breakdown

### Entrypoint — `labagent.py`

The file AgentCore invokes on each request. It:

- Receives a JSON payload with `prompt`, `actorId`, and `sessionId`
- Validates required fields
- Creates a Strands agent via `create_agent()`
- Returns the agent's response

### Agent — `app/agent.py`

Creates and configures the Strands agent with:

- **System prompt** — defines the assistant's personality and behavior
- **Model** — Amazon Nova Pro via Bedrock
- **Tools** — built-in tools from `strands_tools` (calculator, current_time, http_request, use_aws)
- **Memory** — AgentCore Memory with per-user retrieval across three namespaces

### Model Configuration — `app/config.py`

Uses `eu.amazon.nova-pro-v1:0` with temperature 0.3 for consistent responses.

### Memory System

The agent uses AgentCore Memory for persistent, per-user context. The memory ID is stored in AWS SSM Parameter Store and retrieved at runtime.

| Namespace | Purpose | top_k |
|-----------|---------|-------|
| `/users/{actorId}/preferences/` | User preferences | 3 |
| `/users/{actorId}/facts/` | Extracted facts about the user | 5 |
| `/summaries/{actorId}/{sessionId}/` | Conversation summaries | 2 |

Memory strategies configured during setup:
- **FactExtractor** — extracts and stores facts from conversations
- **UserPreferences** — captures user preference signals
- **SessionSummarizer** — summarizes conversations for future context

### Tools

Baseline tools from `strands_tools`:

| Tool | What it does |
|------|-------------|
| `calculator` | Performs mathematical calculations |
| `current_time` | Returns the current date and time |
| `http_request` | Makes HTTP requests to external APIs |
| `use_aws` | Interacts with AWS services via boto3 |

---

## 🚀 Part 1 — Deploy the Baseline Agent

### Prerequisites

- Python 3.12+
- AWS CLI configured with credentials for your AWS account
- Amazon Nova Pro model enabled in Bedrock for your target region
- `bedrock-agentcore-starter-toolkit` installed

### Step 1: Install the AgentCore CLI

```bash
pip install bedrock-agentcore-starter-toolkit
```

### Step 2: Configure the Agent

```bash
agentcore configure \
  --non-interactive \
  --name lab1agent_main \
  --entrypoint labagent.py \
  --deployment-type container \
  --requirements-file requirements.txt \
  --region <YOUR_AWS_REGION>
```

Replace `<YOUR_AWS_REGION>` with your target region (e.g. `eu-central-1`).

### Step 3: Deploy the Agent

```bash
agentcore deploy --agent lab1agent_main
```

This packages your code into a container, pushes it to ECR, and creates the AgentCore runtime.

### Step 4: Verify Deployment

1. Open the **AWS Console**
2. Navigate to **Amazon Bedrock → AgentCore → Agent Runtimes**
3. Confirm your agent (`lab1agent_main`) is listed and in **ACTIVE** state

### Step 5: Test from the AgentCore Console

Select your agent runtime and send test payloads:

```json
{
  "prompt": "Hello, who are you?",
  "actorId": "user-001",
  "sessionId": "session-001"
}
```

```json
{
  "prompt": "What is 1547 * 382?",
  "actorId": "user-001",
  "sessionId": "session-001"
}
```

**Memory test — set a preference:**
```json
{
  "prompt": "I prefer responses in German.",
  "actorId": "user-001",
  "sessionId": "session-001"
}
```

**Memory test — recall in a new session:**
```json
{
  "prompt": "What language do I prefer?",
  "actorId": "user-001",
  "sessionId": "session-002"
}
```

---

## 🔧 Part 2 — Extend the Agent for Restaurant Booking

In Part 2, you will modify this agent to serve as the restaurant's AI assistant.

### Requirements

1. **Update the system prompt** in `app/agent.py` to reflect a restaurant assistant persona

2. **Create custom tools** in `app/tools/` that allow the agent to:
   - Query the RAG knowledge base for menu items, pricing, dietary info, specials, hours, etc.
   - Create and read food orders in DynamoDB
   - Create and read table reservations in DynamoDB
   - Look up order status and reservation details for the current user

3. **Integrate custom tools** into the agent in `app/agent.py`

4. **Configure authentication** — the agent can be configured to accept JWT bearer tokens from the Cognito user pool defined in the business logic backend

### Key Considerations

- Custom tools should interact with DynamoDB tables defined in the business logic backend SAM template
- The RAG knowledge base is a separate component — the agent queries it via a custom tool
- User identity (`actorId`) should map to the authenticated Cognito user
- Keep the agent code focused on AI logic — business infrastructure (tables, auth) belongs in the backend SAM project

Refer to the **lab_description.md** in this repository for full capstone requirements, deliverables, and rubrics.
