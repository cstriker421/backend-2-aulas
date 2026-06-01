import strawberry
from strawberry.asgi import GraphQL
from strawberry.types import Info
from typing import Optional, List

# In-memory store
posts_store = [
    {"id": 1, "title": "Hello GraphQL", "content": "First post!"},
    {"id": 2, "title": "Strawberry is great", "content": "Typed schemas FTW."},
]

users_store = {
    "alice": {"name": "Alice", "role": "admin"},
    "bob":   {"name": "Bob",   "role": "user"},
}

# Simulated token → username map (replace with JWT/session logic in production)
VALID_TOKENS = {
    "token-alice": "alice",
    "token-bob":   "bob",
}

# Auth helper
def get_current_user(info: Info) -> Optional[dict]:
    """
    Extract the bearer token from the request headers and resolve the user.
    Expects:  Authorization: Bearer <token>
    """
    request = info.context["request"]
    auth_header: str = request.headers.get("Authorization", "")
    if not auth_header.startswith("Bearer "):
        return None
    token = auth_header.removeprefix("Bearer ").strip()
    username = VALID_TOKENS.get(token)
    return users_store.get(username) if username else None

# GraphQL Types
@strawberry.type
class Post:
    id: int
    title: str
    content: str

@strawberry.type
class User:
    name: str
    role: str
    posts: List[Post]   # nested field - each user "owns" all posts (demo only)

# Query - supports nested user -> posts
@strawberry.type
class Query:
    @strawberry.field
    def user(self, info: Info, name: str) -> Optional[User]:
        """
        Fetch a user by name together with their posts (nested query).

        Example:
            query {
              user(name: "Alice") {
                name
                role
                posts { id title content }
              }
            }
        """
        match = next(
            (u for u in users_store.values() if u["name"].lower() == name.lower()),
            None,
        )
        if match is None:
            return None
        return User(
            name=match["name"],
            role=match["role"],
            posts=[Post(**p) for p in posts_store],
        )

    @strawberry.field
    def posts(self) -> List[Post]:
        """Return all posts."""
        return [Post(**p) for p in posts_store]

# Mutation — authentication required
@strawberry.type
class Mutation:
    @strawberry.mutation
    def add_post(self, info: Info, title: str, content: str) -> Post:
        """
        Create a new post.  Requires a valid Bearer token in the
        Authorization header; only admins may publish.

        Example:
            mutation {
              addPost(title: "New", content: "Body text") {
                id title content
              }
            }
        """
        current_user = get_current_user(info)

        # Authentication check
        if current_user is None:
            raise PermissionError("Authentication required. Pass a valid Bearer token.")

        # Authorisation check
        if current_user["role"] != "admin":
            raise PermissionError(
                f"Only admins can add posts. Your role: {current_user['role']}"
            )

        new_post = {
            "id": max(p["id"] for p in posts_store) + 1,
            "title": title,
            "content": content,
        }
        posts_store.append(new_post)
        return Post(**new_post)

# Schema & ASGI app
schema = strawberry.Schema(query=Query, mutation=Mutation)
app = GraphQL(schema)


# Run with:  uvicorn challenge.main:app --reload
# Test nested query:
#   curl -X POST http://localhost:8000/graphql \
#     -H "Content-Type: application/json" \
#     -d '{"query":"{ user(name:\"Alice\") { name role posts { id title } } }"}'
#
# Test authenticated mutation (admin token):
#   curl -X POST http://localhost:8000/graphql \
#     -H "Content-Type: application/json" \
#     -H "Authorization: Bearer token-alice" \
#     -d '{"query":"mutation { addPost(title:\"Hi\", content:\"World\") { id title } }"}'
#
# Test rejected mutation (user token):
#   curl -X POST http://localhost:8000/graphql \
#     -H "Authorization: Bearer token-bob" \
#     ...same body...