"""
Simple demo file to test OllamaChat connection without any agent tools.
This helps verify that Ollama is running and accessible.
"""

from langchain_ollama import ChatOllama
from langchain_core.messages import HumanMessage, SystemMessage

def main():
    print("[DEMO] Starting Ollama Chat Demo...")
    print("[DEMO] Initializing ChatOllama...")

    try:
        # Initialize the ChatOllama model
        llm = ChatOllama(
            model="mistral:latest",  # You can change this to any model you have installed
            temperature=0.7,
            base_url="http://localhost:11434"  # Default Ollama URL
        )
        print("[DEMO] ChatOllama initialized successfully!")
        print(f"[DEMO] Model: Mistral:latest")
        print(f"[DEMO] Base URL: http://localhost:11434")
        print("-" * 60)

    except Exception as e:
        print(f"[ERROR] Failed to initialize ChatOllama: {e}")
        print("[ERROR] Make sure Ollama is running with: ollama serve")
        return

    # Simple chat loop
    print("\nWelcome to Ollama Chat Demo!")
    print("Type 'quit', 'exit', or 'q' to exit.")
    print("=" * 60)

    while True:
        try:
            # Get user input
            user_input = input("\nYou: ").strip()

            if user_input.lower() in ['quit', 'exit', 'q']:
                print("[DEMO] Exiting chat demo. Goodbye!")
                break

            if not user_input:
                continue

            print(f"[DEBUG] Sending message to model...")

            # Create messages
            messages = [
                SystemMessage(content="You are a helpful assistant."),
                HumanMessage(content=user_input)
            ]

            print(f"[DEBUG] Messages prepared: {len(messages)} message(s)")

            # Get response from the model
            print(f"[DEBUG] Waiting for model response...")
            response = llm.invoke(messages)

            print(f"[DEBUG] Response received!")
            print(f"[DEBUG] Response type: {type(response)}")

            # Display the response
            print(f"\nAssistant: {response.content}")
            print("-" * 60)

        except KeyboardInterrupt:
            print("\n[DEMO] Interrupted by user. Exiting...")
            break
        except Exception as e:
            print(f"[ERROR] An error occurred: {e}")
            print(f"[DEBUG] Error type: {type(e).__name__}")
            print("[DEBUG] Continuing...")

if __name__ == "__main__":
    main()

