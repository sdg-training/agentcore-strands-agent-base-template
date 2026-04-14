from strands.models import BedrockModel

def get_model():
    return BedrockModel(
        model_id="eu.amazon.nova-pro-v1:0",
        temperature=0.3,
    )
