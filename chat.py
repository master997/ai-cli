"""
AI Chat CLI — a simple terminal chatbot powered by the OpenAI API.
Run: python chat.py
Requires: pip install openai python-dotenv
"""

# ── Section 1: Imports & Environment Setup ────────────────────────────────────
import os
import sys

from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, APIConnectionError, APIStatusError

# Load OPENAI_API_KEY from a .env file if one exists
load_dotenv()


# ── Section 2: Client Initialisation ─────────────────────────────────────────
def make_client() -> OpenAI:
    """Return an OpenAI client, or exit with a clear message if no key is set."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        sys.exit(
            "Error: OPENAI_API_KEY is not set.\n"
            "Add it to a .env file or export it in your shell:\n"
            "  export OPENAI_API_KEY=sk-..."
        )
    return OpenAI(api_key=api_key)


# ── Section 3: Sending a Message ─────────────────────────────────────────────
def chat(client: OpenAI, history: list[dict]) -> str:
    """
    Send the full conversation history to the API and return the reply text.
    Raises specific exceptions so the caller can handle them clearly.
    """
    response = client.chat.completions.create(
        model="gpt-4o-mini",   # fast and cheap; swap to "gpt-4o" for more power
        messages=history,
    )
    return response.choices[0].message.content


# ── Section 4: Pretty Printing ────────────────────────────────────────────────
def print_reply(text: str) -> None:
    """Print the assistant's reply with a clear visual separator."""
    width = 60
    print("\n" + "─" * width)
    print(f"  Assistant:\n")
    # Indent each line slightly for readability
    for line in text.splitlines():
        print(f"  {line}")
    print("─" * width + "\n")


# ── Section 5: Main Chat Loop ─────────────────────────────────────────────────
def main() -> None:
    client = make_client()

    # The conversation history is a list of {"role": ..., "content": ...} dicts.
    # We seed it with a system message that sets the assistant's behaviour.
    history: list[dict] = [
        {
            "role": "system",
            "content": (
                "You are a helpful, concise assistant. "
                "Answer clearly and directly."
            ),
        }
    ]

    print("AI Chat CLI  —  type 'exit' or press Ctrl-C to quit\n")

    while True:
        # Get user input
        try:
            user_input = input("You: ").strip()
        except (KeyboardInterrupt, EOFError):
            print("\nGoodbye.")
            break

        if not user_input:
            continue

        if user_input.lower() in {"exit", "quit", "bye"}:
            print("Goodbye.")
            break

        # Add the user's message to history before sending
        history.append({"role": "user", "content": user_input})

        # Send to the API and handle errors
        try:
            reply = chat(client, history)
        except AuthenticationError:
            print("\nError: Invalid API key. Check your OPENAI_API_KEY and try again.")
            break
        except APIConnectionError:
            print("\nError: Could not reach the OpenAI API. Check your internet connection.")
            continue
        except APIStatusError as e:
            print(f"\nAPI error ({e.status_code}): {e.message}")
            continue

        # Add the assistant's reply to history so context is preserved
        history.append({"role": "assistant", "content": reply})

        print_reply(reply)


if __name__ == "__main__":
    main()
