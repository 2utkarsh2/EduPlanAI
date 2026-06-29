import json

try:
    import google.generativeai as genai
except ImportError:  # Keeps the app usable before optional AI dependencies are installed.
    genai = None


class GeminiService:
    def __init__(self, api_key=None, model_name="gemini-1.5-flash"):
        self.enabled = bool(api_key and genai)
        self.model = None
        if self.enabled:
            genai.configure(api_key=api_key)
            self.model = genai.GenerativeModel(model_name)

    def generate_json(self, prompt):
        if not self.enabled:
            return None
        response = self.model.generate_content(prompt)
        text = response.text.strip()
        if text.startswith("```"):
            text = text.strip("`")
            text = text.replace("json", "", 1).strip()
        return json.loads(text)
