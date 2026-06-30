"""
AI Agents — 03: A Minimal Agent Loop (from scratch, no framework)
=================================================================

This ties everything together into the core "agentic" pattern: the ReAct loop.

    GOAL ──► [ THINK ] ──► need a tool? ──► [ ACT: run tool ] ──► [ OBSERVE ]
                ▲                                                      │
                └──────────────────────────────────────────────────-─┘
                         repeat until the goal is satisfied

Real agents replace `decide_next_step` with an LLM call. Here we hard-code a
tiny "brain" so you can see the MECHANICS clearly and run it offline.
"""

from dataclasses import dataclass, field


# ---------------------------------------------------------------------------
# Tools the agent can use
# ---------------------------------------------------------------------------
def calculator(expression: str) -> str:
    try:
        # NOTE: eval is unsafe with untrusted input — fine for this demo only.
        return str(eval(expression, {"__builtins__": {}}))
    except Exception as e:
        return f"error: {e}"


def lookup(fact: str) -> str:
    facts = {
        "capital of france": "Paris",
        "speed of light": "299,792,458 m/s",
    }
    return facts.get(fact.lower(), "unknown")


TOOLS = {"calculator": calculator, "lookup": lookup}


# ---------------------------------------------------------------------------
# Agent state
# ---------------------------------------------------------------------------
@dataclass
class AgentState:
    goal: str
    history: list = field(default_factory=list)
    done: bool = False
    answer: str = ""


# ---------------------------------------------------------------------------
# The "brain": decide the next action. (Swap this for an LLM call in real life.)
# Returns either ("tool", name, arg) or ("final", answer).
# ---------------------------------------------------------------------------
def decide_next_step(state: AgentState):
    goal = state.goal.lower()

    # Already gathered an observation? Then we can finalize.
    if state.history:
        last = state.history[-1]
        return ("final", f"Result: {last['observation']}")

    if any(op in goal for op in "+-*/") or "calculate" in goal:
        expr = goal.replace("calculate", "").strip()
        return ("tool", "calculator", expr)

    if "capital" in goal or "speed of light" in goal:
        return ("tool", "lookup", state.goal)

    return ("final", "I don't have a tool for that goal.")


# ---------------------------------------------------------------------------
# The agent loop
# ---------------------------------------------------------------------------
def run_agent(goal: str, max_steps: int = 5) -> str:
    state = AgentState(goal=goal)
    print(f"\n🎯 GOAL: {goal}")

    for step in range(1, max_steps + 1):
        action = decide_next_step(state)

        if action[0] == "final":
            state.answer = action[1]
            state.done = True
            print(f"  ✅ step {step}: FINAL -> {state.answer}")
            break

        # action == ("tool", name, arg)
        _, tool_name, arg = action
        print(f"  🤔 step {step}: THINK -> use '{tool_name}' on '{arg}'")
        observation = TOOLS[tool_name](arg)
        print(f"  👀 step {step}: OBSERVE -> {observation}")
        state.history.append({"tool": tool_name, "arg": arg, "observation": observation})

    if not state.done:
        state.answer = "Stopped: reached max steps."
    return state.answer


if __name__ == "__main__":
    run_agent("Calculate 12 * (3 + 4)")
    run_agent("What is the capital of France")

    # TRY IT YOURSELF:
    # - Replace decide_next_step() with a real LLM call that returns JSON
    #   like {"action": "tool"|"final", "tool": "...", "arg": "...", "answer": "..."}.
    # - Add a `web_search` tool and let the agent chain TWO tool calls before
    #   producing a final answer (e.g., search, then calculate).
