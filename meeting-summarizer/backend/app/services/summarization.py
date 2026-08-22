from groq import Groq
from app.config import config
from app.models import MeetingSummary, ActionItem
import json


class SummarizationService:

    def __init__(self):
        if not config.GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is not set in environment variables"
            )

        self.client = Groq(api_key=config.GROQ_API_KEY)

    async def generate_short_summary(self, transcript: str) -> str:
        try:
            response = self.client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": "You are a professional meeting assistant."
                    },
                    {
                        "role": "user",
                        "content": f"""
Summarize this meeting in 2-3 sentences.

Meeting transcript:
{transcript}
"""
                    }
                ],
                temperature=0.3,
                max_tokens=300
            )

            return response.choices[0].message.content

        except Exception as e:
            raise Exception(
                f"Short summary generation failed: {str(e)}"
            )

    async def generate_summary(
        self,
        transcript: str
    ) -> MeetingSummary:

        try:
            response = self.client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[
                    {
                        "role": "system",
                        "content": """
You are an expert meeting assistant.

Return ONLY valid JSON.

The JSON must have exactly these four fields:

{
  "decisions": [],
  "action_items": [],
  "discussion_points": [],
  "next_steps": []
}

Each action item must have this format:

{
  "task": "description of task",
  "assignee": "person responsible or null",
  "deadline": "deadline or null"
}

Rules:
- decisions must be an array of strings
- action_items must be an array of objects
- discussion_points must be an array of strings
- next_steps must be an array of strings
- Use null when assignee or deadline is not mentioned
- Return ONLY JSON
- Do not use markdown
- Do not use ```json
"""
                    },
                    {
                        "role": "user",
                        "content": f"""
Analyze this meeting transcript and extract:

1. Key decisions
2. Action items with assignees and deadlines
3. Important discussion points
4. Next steps

Meeting transcript:

{transcript}
"""
                    }
                ],
                temperature=0.2,
                max_tokens=1500
            )

            content = response.choices[0].message.content

            # Remove accidental markdown code fences
            content = content.replace("```json", "")
            content = content.replace("```", "")
            content = content.strip()

            # Convert JSON text into Python dictionary
            summary = json.loads(content)

            # Convert dictionary into MeetingSummary object
            return MeetingSummary(
                decisions=summary.get("decisions", []),

                action_items=[
                    ActionItem(
                        task=item.get("task", ""),
                        assignee=item.get("assignee"),
                        deadline=item.get("deadline")
                    )
                    for item in summary.get("action_items", [])
                ],

                discussion_points=summary.get(
                    "discussion_points", []
                ),

                next_steps=summary.get(
                    "next_steps", []
                )
            )

        except json.JSONDecodeError as e:
            raise Exception(
                f"Summary returned invalid JSON: {str(e)}"
            )

        except Exception as e:
            raise Exception(
                f"Summary generation failed: {str(e)}"
            )