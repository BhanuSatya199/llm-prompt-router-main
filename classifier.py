import json
import re
from openai import OpenAI

client = OpenAI()

CLASSIFIER_PROMPT = """
Classify the user's intent.

Choose ONE label from:
code
data
writing
career
unclear

Return ONLY JSON:

{
 "intent": "code",
 "confidence": 0.95
}
"""


def local_classifier(message: str):
    text = message.lower()

    if any(word in text for word in ["python", "code", "bug", "function", "sort"]):
        return {"intent": "code", "confidence": 0.8}

    if any(word in text for word in ["average", "mean", "data", "numbers", "statistics"]):
        return {"intent": "data", "confidence": 0.8}

    if any(word in text for word in ["paragraph", "writing", "sentence", "grammar"]):
        return {"intent": "writing", "confidence": 0.8}

    if any(word in text for word in ["career", "job", "interview", "resume"]):
        return {"intent": "career", "confidence": 0.8}

    return {"intent": "unclear", "confidence": 0.5}


def classify_intent(message: str):
    try:

        response = client.responses.create(
            model="gpt-4.1-mini",
            input=[
                {"role": "system", "content": CLASSIFIER_PROMPT},
                {"role": "user", "content": message}
            ]
        )

        content = response.output_text
        content = re.sub(r"```json|```", "", content).strip()

        parsed = json.loads(content)

        return {
            "intent": parsed.get("intent", "unclear"),
            "confidence": float(parsed.get("confidence", 0.0))
        }

    except Exception as e:
       print("REAL ERROR:", e)
       print("OpenAI failed, using local classifier.")
       return local_classifier(message)