from strands import Agent
from app.config import get_model
from strands_tools import calculator, current_time, http_request, use_aws
from bedrock_agentcore.memory.integrations.strands.session_manager import AgentCoreMemorySessionManager
from bedrock_agentcore.memory.integrations.strands.config import AgentCoreMemoryConfig, RetrievalConfig
import boto3

SYSTEM_PROMPT = """
    You are a helpful AI assistant.
    Be concise, accurate, and professional.
"""

def create_agent(session_id: str, user_id: str) -> Agent:

    # get memory id from parameter store
    ssm = boto3.client('ssm')
    
    get_memory_id = ssm.get_parameter(Name="/agents/lab1agent_main/memoryId")
    memory_id = get_memory_id["Parameter"]["Value"]

    # extract user id from payload 
    actor_id = user_id

    # Create memory configuration with long-term retrieval
    memory_config = AgentCoreMemoryConfig(
        memory_id=memory_id,
        actor_id=actor_id,
        session_id=session_id,
        retrieval_config={
            f"/users/{actor_id}/preferences/": RetrievalConfig(top_k=3),
            f"/users/{actor_id}/facts/": RetrievalConfig(top_k=5),
            f"/summaries/{actor_id}/{session_id}/": RetrievalConfig(top_k=2),
        },    
    )

    # Create memory session manager
    session_manager = AgentCoreMemorySessionManager(
        agentcore_memory_config=memory_config,
        region_name="eu-central-1",
    )

    return Agent(
        system_prompt=SYSTEM_PROMPT,
        model=get_model(),
        tools=[calculator, current_time, http_request, use_aws],
        session_manager=session_manager,
        callback_handler=None
    )
