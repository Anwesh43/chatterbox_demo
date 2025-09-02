import ollama


class LLMHelper:
    @staticmethod
    def generate(prompt: str) -> str:
        response = ollama.generate(prompt=prompt, model="llama3.2")
        return response["response"]
