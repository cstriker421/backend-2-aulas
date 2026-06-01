"""
Challenge: Enhance the agent to handle multiple queries with different
           responses based on keywords (mapping-dictionary approach).

Design
------
- RESPONSE_MAP is the single source of truth for keyword → response.
- EnhancedAgent._dispatch() does two-pass matching: exact first,
  then substring scan, so "tell me about python" hits "python".
- No LLM or API key required.
"""


# ──────────────────────────────────────────────
# 1. Keyword → Response mapping
# ──────────────────────────────────────────────

RESPONSE_MAP: dict[str, str] = {
    "hello": (
        "Hello! Welcome to the multi-query AI agent. "
        "Try asking me about Python, CrewAI, agents, or the weather!"
    ),
    "python": (
        "Python is a versatile, high-level programming language loved for its "
        "readability and vast ecosystem. It powers web apps, data science, AI, and more."
    ),
    "crewai": (
        "CrewAI is an open-source framework for orchestrating autonomous AI agents. "
        "It lets you define Agents, Tasks, and Crews that collaborate to solve complex problems."
    ),
    "agent": (
        "An AI agent is an autonomous entity that perceives its environment, "
        "reasons about it, and takes actions to achieve a goal — often using tools."
    ),
    "weather": (
        "I'm not connected to a live weather API, but I can tell you that "
        "the weather in Algarve, Portugal is usually sunny and warm!"
    ),
    "help": (
        "I can answer questions about: "
        + ", ".join(["hello", "python", "crewai", "agent", "weather"])
        + ". Just include one of these keywords in your message."
    ),
}

DEFAULT_RESPONSE = (
    "I'm not sure how to answer that yet. "
    "Try asking about: " + ", ".join(RESPONSE_MAP.keys()) + "."
)


# ──────────────────────────────────────────────
# 2. Enhanced agent class
# ──────────────────────────────────────────────

class EnhancedAgent:
    """An agent that handles multiple queries via keyword mapping."""

    # ── 2a. Initialise ────────────────────────────────────────
    def __init__(self, name: str = "Multi-Topic Responder") -> None:
        self.name = name
        self.response_map = RESPONSE_MAP
        print(f"[{self.name}] Agent initialised with {len(self.response_map)} topics.")

    # ── 2b. Tool: multi-keyword dispatch ─────────────────────
    def _dispatch(self, query: str) -> str:
        """
        Two-pass keyword lookup:
        1. Exact match  — highest priority.
        2. Substring    — 'tell me about python' still resolves to 'python'.
        Falls back to DEFAULT_RESPONSE if nothing matches.
        """
        normalised = query.strip().lower()

        # Pass 1 — exact match
        if normalised in self.response_map:
            return self.response_map[normalised]

        # Pass 2 — substring / partial match
        for keyword, response in self.response_map.items():
            if keyword in normalised:
                return response

        return DEFAULT_RESPONSE

    # ── 2c. Response logic ────────────────────────────────────
    def process(self, query: str) -> str:
        """Run the agent: log, dispatch through keyword map, return result."""
        print(f"[{self.name}] Received query: {query!r}")
        response = self._dispatch(query)
        print(f"[{self.name}] Response: {response!r}")
        return response


# ──────────────────────────────────────────────
# 3. Entry-point  (no args → demo all keywords)
# ──────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1:
        queries = [" ".join(sys.argv[1:])]
    else:
        # Demo: cycle through every registered keyword + an unknown query
        queries = list(RESPONSE_MAP.keys()) + ["what is the meaning of life?"]

    agent = EnhancedAgent()

    for q in queries:
        print("\n" + "=" * 55)
        print(f"  Query : {q!r}")
        print("=" * 55)
        result = agent.process(q)
        print(f"\n  Result: {result}")

    print("\n" + "=" * 55 + "\n")