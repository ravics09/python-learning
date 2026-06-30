"""
AI Agents — 01: Calling an LLM (the foundation)
================================================

Before you can build an "agent", you need to talk to a language model.
This shows the canonical pattern with the OpenAI SDK, plus a MOCK fallback
so the file runs even without an API key or internet.

Install:  pip install openai python-dotenv
Set a key: create a .env file containing  OPENAI_API_KEY=sk-...

NOTE FOR MERN DEVS: This is just an HTTP API call under the hood — same
mental model as calling any REST API from your Express backend.
"""

import os


def call_llm_real(prompt: str) -> str:
    """Call a real LLM. Requires `openai` installed and OPENAI_API_KEY set."""
    from openai import OpenAI                # imported lazily

    client = OpenAI()                        # reads OPENAI_API_KEY from env
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": "You are a concise helpful assistant."},
            {"role": "user", "content": prompt},
        ],
        temperature=0.7,                     # 0 = deterministic, 1 = creative
    )
    return response.choices[0].message.content


def call_llm_mock(prompt: str) -> str:
    """A fake 'LLM' so this script runs offline. Replace with the real call."""
    return (
        f"[MOCK RESPONSE] You asked: '{prompt}'. "
        "Set OPENAI_API_KEY and install `openai` to get a real answer."
    )


def ask(prompt: str) -> str:
    """Use the real LLM if configured, otherwise fall back to the mock."""
    if os.environ.get("OPENAI_API_KEY"):
        try:
            return call_llm_real(prompt)
        except Exception as e:               # network/SDK/key issues
            return f"[ERROR calling LLM: {e}] Falling back.\n" + call_llm_mock(prompt)
    return call_llm_mock(prompt)


if __name__ == "__main__":
    print(ask("Explain what an API is in one sentence."))

    # --- Key concepts to remember ---
    # 1. messages: a list of {role, content}. Roles: system / user / assistant.
    # 2. system prompt: sets the assistant's persona and rules.
    # 3. temperature: controls randomness/creativity.
    # 4. The model is STATELESS — YOU send the full conversation each call.
    #    (To give "memory", append previous messages to the list yourself.)

    # TRY IT YOURSELF:
    # - Build a tiny chat loop that keeps a `messages` list and appends each
    #   user/assistant turn so the model remembers the conversation.
