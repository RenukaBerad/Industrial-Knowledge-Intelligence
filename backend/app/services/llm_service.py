from groq import (
    Groq,
    APIConnectionError,
    APITimeoutError,
    APIStatusError,
    RateLimitError,
    AuthenticationError
)

from app.core.config import GROQ_API_KEY

client = Groq(api_key=GROQ_API_KEY)


class LLMServiceError(Exception):
    pass


def generate_response(prompt):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-120b",
            #model="invalid-test-model",
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response.choices[0].message.content

    except RateLimitError as e:
        raise LLMServiceError("Groq API rate limit exceeded.") from e

    except APITimeoutError as e:
        raise LLMServiceError("Groq API request timed out.") from e

    except APIConnectionError as e:
        raise LLMServiceError("Unable to connect to Groq API.") from e

    except AuthenticationError as e:
        raise LLMServiceError("Groq API authentication failed.") from e

    except APIStatusError as e:
        raise LLMServiceError("Groq API returned an error.") from e