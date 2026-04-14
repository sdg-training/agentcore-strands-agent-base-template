import json
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from app.agent import create_agent

app = BedrockAgentCoreApp()

@app.entrypoint
def invoke(payload):
    print(json.dumps(payload, indent=2))
    """
    AgentCore invocation entrypoint.
    """

    user_message = payload.get("prompt", "Hello")
    actor_id = payload.get("actorId")
    session_id = payload.get("sessionId")

    if not actor_id or not session_id:
        return {
            "error": "actorId and sessionId are required"
        }

    agent = create_agent(
        user_id=actor_id,
        session_id=session_id,
    )

    result = agent(user_message)

    return {
        "result": result.message
    }

if __name__ == "__main__":
    app.run()
