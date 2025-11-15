import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()

class ClaudeChat:
    def __init__(self):
        api_key = os.getenv("ANTHROPIC_API_KEY")
        if not api_key:
            raise ValueError("ANTHROPIC_API_KEY not found in environment variables. Please set it in .env file.")
        self.client = Anthropic(api_key=api_key)
        self.model = "claude-3-5-sonnet"
        self.conversation_history = []
    
    def chat(self, message, system_prompt=None):
        """Send a message to Claude and get a response."""
        try:
            messages = self.conversation_history.copy()
            messages.append({"role": "user", "content": message})
            
            kwargs = {
                "model": self.model,
                "max_tokens": 1024,
                "messages": messages
            }
            
            if system_prompt:
                kwargs["system"] = system_prompt
            
            response = self.client.messages.create(**kwargs)
            assistant_message = response.content[0].text
            
            # Update conversation history
            self.conversation_history.append({"role": "user", "content": message})
            self.conversation_history.append({"role": "assistant", "content": assistant_message})
            
            return assistant_message
        except Exception as e:
            return f"Error: {str(e)}"
    
    def clear_history(self):
        """Clear the conversation history."""
        self.conversation_history = []


def main():
    print("🤖 Claude API Hackathon - Chat Interface")
    print("=" * 50)
    print("Type 'exit' or 'quit' to end the conversation")
    print("Type 'clear' to clear conversation history")
    print("=" * 50)
    print()
    
    try:
        chat = ClaudeChat()
    except ValueError as e:
        print(f"❌ {e}")
        print("\nPlease create a .env file with your ANTHROPIC_API_KEY")
        return
    
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            if not user_input:
                continue
            
            if user_input.lower() in ['exit', 'quit']:
                print("\n👋 Goodbye!")
                break
            
            if user_input.lower() == 'clear':
                chat.clear_history()
                print("✓ Conversation history cleared")
                continue
            
            print("\nClaude: ", end="", flush=True)
            response = chat.chat(user_input)
            print(response)
            
        except KeyboardInterrupt:
            print("\n\n👋 Goodbye!")
            break
        except Exception as e:
            print(f"\n❌ Error: {str(e)}")


if __name__ == "__main__":
    main()

