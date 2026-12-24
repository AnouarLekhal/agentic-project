import sys

from anthropic import Anthropic
from dotenv import load_dotenv

# Console Windows : forcer l'UTF-8 pour éviter les caractères "�".
sys.stdout.reconfigure(encoding="utf-8")

# Charge ANTHROPIC_BASE_URL, ANTHROPIC_API_KEY et LITELLM_MODEL depuis .env (prioritaire).
load_dotenv(override=True)

client = Anthropic()  # lit ANTHROPIC_BASE_URL et ANTHROPIC_API_KEY

response = client.messages.create(
    model="anthropic.claude-opus-5-5",
    max_tokens=1024,
    system="You are a helpful assistant.",
    messages=[
        {"role": "user", "content": "Say hello world."}
    ],
)
print(response.content[0].text)
#
# if response.stop_reason == "refusal":
#     print(f"Refused: {response.stop_details}")
# else:
#     # Opus 5.5 always thinks, so content[0] may be a thinking block - pick the text blocks.
#     print("".join(block.text for block in response.content if block.type == "text"))
