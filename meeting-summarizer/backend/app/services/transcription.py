from groq import Groq
from app.config import config


class TranscriptionService:

    def __init__(self):
        if not config.GROQ_API_KEY:
            raise ValueError(
                "GROQ_API_KEY is not set in environment variables"
            )

        self.client = Groq(api_key=config.GROQ_API_KEY)

    async def transcribe(self, audio_path: str) -> str:
        try:
            with open(audio_path, "rb") as audio_file:

                response = self.client.audio.transcriptions.create(
                    file=audio_file,
                    model="whisper-large-v3-turbo",
                    response_format="text"
                )

            transcript = response

            print("📝 Transcript:")
            print(transcript)

            return transcript

        except Exception as e:
            raise Exception(
                f"Transcription failed: {str(e)}"
            )