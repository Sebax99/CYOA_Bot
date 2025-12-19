from google import genai

import json

class ResponseOptions():
    def __init__(self, context=None, think=False):
        self.context=context
        self.think=False


class LLMClient():
    def __init__(self, llm_config_path: str):
        with open(llm_config_path, 'r') as f:
            parsed_json = json.load(f)
            gemini_config = parsed_json["gemini"]

        self.client = genai.Client(api_key=gemini_config["api_key"])
        self.model = gemini_config["model"]
        self.contents = ""

    def generate_response(self, prompt: str, options: ResponseOptions):
        response = self.client.models.generate_content(
            model=self.model,
            contents=prompt,

            config=genai.types.GenerateContentConfig(
                system_instruction=options.context,
                thinking_config=genai.types.ThinkingConfig(
                    thinking_budget=1 if options.think else 0)

            )

        )

        return response.text
    