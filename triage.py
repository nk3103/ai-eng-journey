from dotenv import load_dotenv
from anthropic import Anthropic
from typing import Literal
from pydantic import BaseModel, Field, ValidationError

load_dotenv()
client = Anthropic()

class Review(BaseModel):
    category: Literal["bug","feature_request","praise","other"]
    severity: int = Field(ge=1,le=5)
    summary: str

SYSTEM_PROMPT = f"""You classify app store reviews.

Reply with a single JSON object and nothing else. No explanation, no markdown
code fences. The severity should strictly be between 1 and 5 only.

severity is 1 (trivial) to 5 (critical). summary is one short sentence.

The JSON must match this schema:
{Review.model_json_schema()}
"""

def add_user_message(messages,text):
    user_message = {"role": "user", "content":text}
    messages.append(user_message)

def add_assistant_message(messages,text):
    assistant_message = {"role":"assistant","content":text}
    messages.append(assistant_message)

def call_model(messages):
    message = client.messages.create(
            model="claude-haiku-5-5",
            max_tokens=1000,
            system = SYSTEM_PROMPT,
            messages=messages
        )
    return "".join(block.text for block in message.content if block.type == "text")

def strip_fences(text):
    text = text.strip()
    if text.startswith("```"):
        text = text.split("\n", 1)[1]
        text = text.rsplit("```", 1)[0]
    return text.strip()

def extract(review_txt: str) -> Review:
    messages=[]
    add_user_message(messages,review_txt)
    for attempt in range(3):
        raw = call_model(messages)
        try:
            return Review.model_validate_json(strip_fences(raw))
        except ValidationError as e:
            print("retrying...")
            add_assistant_message(messages,raw)
            add_user_message(messages,f"That reply was invalid:\n{e}\nReply again with corrected JSON only.")

    raise RuntimeError("could not give a valid attempt after 3 retries ")

reviews = [
    "App crashes every time I open the payments tab. Lost my transaction!",
    "Would love a dark mode option.",
    "meh",
]
if __name__ == "__main__":
    for r in reviews:
        review = extract(r)
        print(f"{review.category}|{review.severity}|{review.summary}")
