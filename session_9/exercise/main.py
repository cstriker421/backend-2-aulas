import strawberry
from strawberry.asgi import GraphQL

# In-memory "database" for the user
user_store = {"name": "Alice"}

# Types
@strawberry.type
class User:
    name: str

# Query
@strawberry.type
class Query:
    @strawberry.field
    def user(self) -> User:
        """Return the current user."""
        return User(name=user_store["name"])

# Mutation
@strawberry.type
class Mutation:
    @strawberry.mutation
    def update_user_name(self, new_name: str) -> User:
        """Update the user's name and return the updated user."""
        if not new_name.strip():
            raise ValueError("Name cannot be empty.")
        user_store["name"] = new_name
        return User(name=user_store["name"])


# Schema & ASGI app
schema = strawberry.Schema(query=Query, mutation=Mutation)
app = GraphQL(schema)

# Run with:  uvicorn exercise.main:app --reload
# Example queries (GraphQL Playground at http://localhost:8000/graphql):
#
#   query {
#     user { name }
#   }
#
#   mutation {
#     updateUserName(newName: "Bob") { name }
#   }