"""
LLM (Large Language Model) Service
Generates AI responses using Groq LLaMA API
"""

from groq import Groq
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent))
from config.settings import GROQ_API_KEY, GROQ_LLM_MODEL


class LLMService:
    def __init__(self, system_prompt=None):
        self.client = Groq(api_key=GROQ_API_KEY)
        self.model = GROQ_LLM_MODEL
        self.system_prompt = system_prompt or "You are a helpful AI assistant."
        self.conversation_history = []

    def generate_response(self, user_message, include_history=True):
        """
        Generate AI response to user message

        Args:
            user_message: User's input text
            include_history: Whether to use conversation history

        Returns:
            AI generated response text
        """
        try:
            # Build messages
            if include_history:
                messages = self.conversation_history.copy()
            else:
                messages = []

            # Add system message
            messages.insert(0, {
                "role": "system",
                "content": self.system_prompt
            })

            # Add current user message
            messages.append({
                "role": "user",
                "content": user_message
            })

            # Call Groq API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=messages,
                max_tokens=1024,
                temperature=0.7
            )

            assistant_message = response.choices[0].message.content

            # Update conversation history
            if include_history:
                self.conversation_history.append({
                    "role": "user",
                    "content": user_message
                })
                self.conversation_history.append({
                    "role": "assistant",
                    "content": assistant_message
                })

            return assistant_message

        except Exception as e:
            return f"Error generating response: {str(e)}"

    def clear_history(self):
        """Clear conversation history"""
        self.conversation_history = []

    def set_system_prompt(self, prompt):
        """Set a new system prompt"""
        self.system_prompt = prompt


# Example usage
if __name__ == "__main__":
    llm = LLMService(
        system_prompt="You are a friendly and helpful AI assistant named VoiceBot."
    )

    response = llm.generate_response("Hello! What can you do?")
    print(f"AI: {response}")

    response = llm.generate_response("Can you tell me a joke?")
    print(f"AI: {response}")
