# AI-Powered Restaurant Booking Application — Capstone Lab Description

## Project Description

This capstone project brings together multiple cloud and AI components to build a fully functional, AI-powered restaurant booking application. Trainees will deploy a conversational AI agent, connect it to a serverless backend, integrate a RAG knowledge base for restaurant-specific information, and build a frontend chat interface with user authentication.

The capstone is structured in two parts: Part 1 focuses on deploying the baseline components as provided, and Part 2 requires extending them to deliver the full restaurant booking experience.

## Business Context

You are part of a cloud engineering team building an AI-powered assistant for a restaurant. Customers should be able to:

- Sign up and sign in to the application
- Browse the restaurant menu through natural language conversation
- Place food orders via a chat interface
- Make table reservations through the same chat interface
- Get answers about the restaurant (hours, location, dietary options, specials, etc.)

The system must be secure, serverless, and composed of clearly separated components — each in its own repository.

## Capstone Components

The capstone consists of four separate projects/repositories:

| # | Component | Description |
|---|-----------|-------------|
| 1 | **AgentCore Backend** | Strands agent deployed to Amazon Bedrock AgentCore — the AI brain of the application |
| 2 | **Business Logic Backend** | SAM project with API Gateway, Lambda functions, DynamoDB, Cognito, and Amplify hosting |
| 3 | **RAG Knowledge Base** | Bedrock Knowledge Base ingesting restaurant menus, policies, and information |
| 4 | **Frontend Application** | Web-based chat interface with Cognito authentication, hosted on AWS Amplify |

Each component must live in its own GitHub repository. The frontend code is separate from the backend project but deploys to an Amplify resource defined in the backend SAM template.

## High-Level Architecture

```text
User → Frontend (Amplify)
  → Cognito (Sign Up / Sign In — email & password)
  → API Gateway (Business Logic Backend)
    → Lambda Functions
      → Bedrock AgentCore Runtime (Agent Backend)
        → Strands Agent
          → Amazon Nova Pro (LLM)
          → Custom Tools (DynamoDB access, RAG queries)
          → AgentCore Memory (user context)
        → RAG Knowledge Base (restaurant menu & info)
      → DynamoDB (orders, reservations)
```

---

## Part 1 — Deploy Baseline Components

Part 1 requires deploying the two provided template projects without modification.

### 1A: Deploy the AgentCore Backend

A baseline agent project is provided at the [template GitHub repository](https://github.com/sdg-training/agentcore-strands-agent-base-template) . This agent is a Strands-based conversational assistant running on Bedrock AgentCore with memory and built-in tools.

**Tasks:**
- Clone the agent template repository
- Open an AWS CLI-configured terminal
- Run `agentcore configure` to register the agent
- Run `agentcore deploy` to deploy the agent to your AWS account
- Verify the agent is in ACTIVE state in the Bedrock AgentCore Console
- Test the agent directly from the AgentCore Console with sample prompts

Refer to the **README.md** in the agent repository for detailed deployment steps, component breakdown, and test payloads.

### 1B: Deploy the Business Logic Backend

A baseline SAM project is provided at the [template GitHub repository](https://github.com/sdg-training/serverless-backend-base-template) . This project deploys a Lambda function behind API Gateway that proxies requests to the AgentCore agent.

**Tasks:**
- Clone the backend SAM template repository
- Update the SSM parameter name or agent runtime ARN to point to your deployed agent
- Run `sam build` and `sam deploy --guided` to deploy the stack
- Test the `/test-agent` endpoint with a POST request containing `prompt`, `user_id`, and `session_id`
- Verify end-to-end flow: API Gateway → Lambda → AgentCore → Agent response

Refer to the **README.md** in the backend repository for detailed deployment steps and testing instructions.

### Part 1 Deliverables

- Agent deployed and ACTIVE in AgentCore Console
- SAM backend deployed with working API Gateway endpoint
- Successful end-to-end test: HTTP request → API Gateway → Lambda → AgentCore → response

---

## Part 2 — Extend to Restaurant Booking Application

Part 2 requires extending all components to deliver the full restaurant booking experience.

### 2A: Build the RAG Knowledge Base

Build a Bedrock Knowledge Base that internalizes restaurant-specific information. Trainees have completed a prior lab on [building and accessing RAG systems](https://github.com/sdg-training/aws-serverless-rag) — apply that knowledge here.

**Requirements:**
- Create a knowledge base with restaurant menu items, pricing, dietary information, specials, hours, location, reservation policies, etc.
- Documents should be stored in S3 and ingested into the knowledge base
- The knowledge base must be queryable by the agent

### 2B: Extend the AgentCore Backend (Agent)

Modify the agent to serve as the restaurant's AI assistant.

**Requirements:**
- Update the system prompt to reflect the restaurant assistant persona
- Create custom tools in `app/tools/` that allow the agent to:
  - Query the RAG knowledge base for menu and restaurant information
  - Create, read, and manage food orders in DynamoDB
  - Create, read, and manage table reservations in DynamoDB
  - Look up order status and reservation details for the current user
- Integrate the custom tools into the agent
- Configure the agent to accept JWT bearer tokens from the Cognito user pool for authentication |or|  require authenticated access to the lambda fucntion that accesses or invokes the agent.

### 2C: Extend the Business Logic Backend (SAM Project)

Extend the SAM template and Lambda functions to support the full application.

**Requirements:**
- Add DynamoDB tables for orders and reservations
- Add a Cognito User Pool with email/password authentication
- Add an Amplify resource for hosting the frontend application
- Add or modify Lambda functions as needed for the business logic layer
- Secure API Gateway endpoints with Cognito authorizer
- Ensure the Lambda functions pass authenticated user context to the AgentCore agent

### 2D: Build the Frontend Application

Build a web-based frontend with a chat interface for interacting with the restaurant assistant.

**Requirements:**
- Cognito-based sign-up and sign-in (email and password)
- Chat interface for conversing with the restaurant AI assistant
- Users can place orders and make reservations through the chat
- Frontend code lives in its own repository
- Deploys to the Amplify resource defined in the backend SAM template

---

## Key Considerations

- **Separation of concerns:** Each component (agent, backend, RAG, frontend) must be in its own GitHub repository
- **Authentication:** The agent can be configured to use JWT bearer tokens from the Cognito user pool. User identity should flow from frontend → backend → agent
- **Frontend deployment:** Frontend code is in a separate repo but deploys to the Amplify resource defined in the backend SAM template
- **RAG independence:** The RAG knowledge base is a standalone component — the agent accesses it via custom tools, not directly coupled

---

## Deliverables

- Public GitHub repository URL for the **modified AgentCore backend** (agent with custom tools)
- Public GitHub repository URL for the **modified business logic backend** (SAM project with DynamoDB, Cognito, Amplify, etc.)
- Public GitHub repository URL for the **RAG knowledge base** project
- Public GitHub repository URL for the **frontend application** code
- Live demonstration during one-on-one lab review session

During review, trainees must be able to:

- Demonstrate Part 1 baseline deployment (agent + backend)
- Show the full end-to-end flow: sign in → chat → order/reservation → agent response
- Explain how each component connects to the others
- Explain how authentication flows from frontend through to the agent
- Describe the RAG setup and how the agent queries it
- Walk through the custom tools and how they interact with DynamoDB
- Identify trade-offs, limitations, and potential improvements

---

## Rubrics

### Part 1 — Baseline Deployment (20 points)

- AgentCore agent deployed and in ACTIVE state — (5 pts)
- Agent tested successfully from the AgentCore Console — (5 pts)
- SAM backend deployed with working API Gateway endpoint — (5 pts)
- End-to-end test successful: API → Lambda → AgentCore → response — (5 pts)

### Part 2A — RAG Knowledge Base (15 points)

- Knowledge base created with restaurant-relevant documents (menu, policies, info) — (5 pts)
- Documents successfully ingested and indexed — (5 pts)
- Knowledge base is queryable and returns relevant results — (5 pts)

### Part 2B — Extended Agent (20 points)

- System prompt updated for restaurant assistant persona — (3 pts)
- Custom tools created for order management (create/read orders in DynamoDB) — (5 pts)
- Custom tools created for reservation management (create/read reservations in DynamoDB) — (5 pts)
- Custom tool for querying the RAG knowledge base — (4 pts)
- Agent correctly uses tools based on user intent — (3 pts)

### Part 2C — Extended Backend (20 points)

- DynamoDB tables for orders and reservations defined in SAM template — (5 pts)
- Cognito User Pool with email/password auth defined in SAM template — (5 pts)
- API Gateway secured with Cognito authorizer — (5 pts)
- Amplify resource defined in SAM template for frontend hosting — (5 pts)

### Part 2D — Frontend Application (15 points)

- Cognito sign-up and sign-in working (email/password) — (5 pts)
- Chat interface functional and connected to backend API — (5 pts)
- Users can place orders and make reservations through chat — (5 pts)

### Understanding & Explanation (10 points)

- Trainee can explain the full architecture and data flow — (3 pts)
- Trainee can explain authentication flow (Cognito → API → Agent) — (3 pts)
- Trainee can identify at least two limitations or areas for improvement — (2 pts)
- Code is well-structured and documented — (2 pts)

### Extra Credit (up to 10 points)

- Comprehensive architecture diagram (diagram-as-code or draw.io)
- Order/reservation confirmation or status tracking features
- Additional agent capabilities beyond the base requirements
- Proper IAM least-privilege policies throughout
