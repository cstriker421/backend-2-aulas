"""
Exercise: A simple AI agent that returns a predefined message
          when given a specific input — no LLM required.

Design
------
- SimpleAgent is a plain Python class (no CrewAI LLM overhead).
- The "tool" is a regular method: _predefined_response_tool().
- process() is the public interface: initialise → lookup → respond.
"""


# ──────────────────────────────────────────────
# 1. Predefined response configuration
# ──────────────────────────────────────────────

PREDEFINED_QUERY    = "hello"
PREDEFINED_RESPONSE = "Hello! I am a simple AI agent. How can I help you today?"


# ──────────────────────────────────────────────
# 2. Agent class
# ──────────────────────────────────────────────

class SimpleAgent:
    """A minimal agent that returns a single predefined response."""

    # ── 2a. Initialise the agent ──────────────────────────────
    def __init__(self, name: str = "Simple Responder") -> None:
        self.name = name
        print(f"[{self.name}] Agent initialised.")

    # ── 2b. Tool: predefined response lookup ──────────────────
    def _predefined_response_tool(self, query: str) -> str:
        """
        Returns the predefined response when the query matches the
        expected keyword, otherwise returns a fallback message.
        """
        if query.strip().lower() == PREDEFINED_QUERY:
            return PREDEFINED_RESPONSE
        return (
            f"I only understand '{PREDEFINED_QUERY}' right now. "
            f"You sent: '{query}'"
        )

    # ── 2c. Response logic for a specific query ───────────────
    def process(self, query: str) -> str:
        """Run the agent: log the query, call the tool, return the result."""
        print(f"[{self.name}] Received query: {query!r}")
        response = self._predefined_response_tool(query)
        print(f"[{self.name}] Response: {response!r}")
        return response


# ──────────────────────────────────────────────
# 3. Entry-point
# ──────────────────────────────────────────────

if __name__ == "__main__":
    import sys

    query = " ".join(sys.argv[1:]) if len(sys.argv) > 1 else PREDEFINED_QUERY

    agent = SimpleAgent()

    print("\n" + "=" * 50)
    print(f"  Query : {query!r}")
    print("=" * 50)
    result = agent.process(query)
    print(f"\n  Result: {result}")
    print("=" * 50 + "\n")