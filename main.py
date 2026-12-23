
import os
import json
from dotenv import load_dotenv
from google import genai

# Load API key
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("Gemini API key not found in .env")

# Connect to Gemini
client = genai.Client(api_key=api_key)

# Load generated sensor data
with open("sensor_data.json", "r", encoding="utf-8") as f:
    events = json.load(f)

# Select one event for testing
event = next(e for e in events if e["event_id"] == "A102")

# AI decision-making instructions
prompt = f"""
You are an AI Security Decision Agent
for a Self-Storage Facility.

Analyze the following camera and sensor event.

EVENT DATA:
{json.dumps(event, indent=2)}

Your responsibilities:

1. Understand the camera observation.
2. Understand the sensor observation.
3. Compare camera and sensor evidence.
4. Evaluate the event severity.
5. Check whether the supplied category
   and status are appropriate.
6. Explain your decision.
7. Recommend the next action.

Return your response using these sections:

EVENT ID:
OBSERVED ACTIVITY:
CAMERA ANALYSIS:
SENSOR ANALYSIS:
RISK ASSESSMENT:
DECISION:
RECOMMENDED ACTION:
HUMAN APPROVAL REQUIRED:

Important:
- Do not invent missing evidence.
- Distinguish observed facts from assumptions.
- Do not automatically authorize physical actions.
- Escalate serious security incidents for
  human review.
"""

# Send event to Gemini
response = client.models.generate_content(
    model="gemini-3.5-flash-lite",
    contents=prompt
)

print("\n========== GEMINI AI ANALYSIS ==========\n")
print(response.text)
