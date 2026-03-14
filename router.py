from openai import OpenAI
from prompts import SYSTEM_PROMPTS
from logger import log_route

client = OpenAI()


def route_and_respond(message: str, intent_data: dict):

    intent = intent_data["intent"]
    confidence = intent_data["confidence"]

    if intent == "unclear":

        response = (
            "I'm not sure what you need. "
            "Are you asking about coding, data analysis, writing help, or career advice?"
        )

        log_route(intent, confidence, message, response)
        return response

    system_prompt = SYSTEM_PROMPTS.get(intent)

    try:

        completion = client.responses.create(
            model="gpt-4.1-mini",
            input=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": message}
            ]
        )

        final_response = completion.output_text

    except Exception as e:
        print("ROUTER ERROR:", e)
        final_response = (
            f"(Fallback Response)\n\n"
            f"The request was classified as **{intent}**.\n\n"
            f"User question: {message}\n\n"
            f"The system could not reach the AI model due to a connection issue."
        )

    log_route(intent, confidence, message, final_response)

    return final_response