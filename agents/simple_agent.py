class SimpleAgent:

    def run(self, prompt: str):

        if "hello" in prompt.lower():
            return "Hello! How can I help you?"

        if "weather" in prompt.lower():
            return "I cannot access weather yet."

        return f"You said: {prompt}"
