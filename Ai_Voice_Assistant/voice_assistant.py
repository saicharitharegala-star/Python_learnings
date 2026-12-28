import os
from pathlib import Path

import certifi
from dotenv import load_dotenv

# The WebSocket client uses Python's default SSL trust store.  This virtual
# environment provides certifi's current CA bundle, so use it when no custom
# certificate bundle has been configured.
os.environ.setdefault("SSL_CERT_FILE", certifi.where())

load_dotenv(Path(__file__).with_name(".env"))

AGENT_ID = os.getenv("AGENT_ID")
API_KEY = os.getenv("API_KEY")

if not AGENT_ID or not API_KEY:
    raise RuntimeError(
        "Set AGENT_ID and API_KEY in Ai_Voice_Assistant/.env before starting the assistant."
    )

from elevenlabs.client import ElevenLabs
from elevenlabs.conversational_ai.conversation import Conversation, ConversationInitiationData
from elevenlabs.conversational_ai.default_audio_interface import DefaultAudioInterface

schedule = "CS class at 10:00 AM, Meeting at 2:00 PM, Gym at 6:00 PM"

config = ConversationInitiationData(
    dynamic_variables={"schedule": schedule},
)

client = ElevenLabs(api_key=API_KEY)

def print_agent_response(response):
    print(f"Agent: {response}")

def print_user_transcript(transcript):
    print(f"User: {transcript}")

conversation = Conversation(
    client,
    AGENT_ID,
    config=config,
    requires_auth=True,
    audio_interface=DefaultAudioInterface(),
    callback_agent_response=print_agent_response,
    callback_user_transcript=print_user_transcript
)

conversation.start_session()

