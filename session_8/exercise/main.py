"""
Run with:
    uv run uvicorn main:app --reload
"""

import re
import bleach
from fastapi import FastAPI, Query, HTTPException
from pydantic import BaseModel, field_validator, Field

app = FastAPI(
    title="Safe Input API",
    description="Demonstrates input validation and sanitisation with FastAPI",
)

# Allowed HTML tags/attributes for the bleach sanitiser (empty = strip all)
ALLOWED_TAGS: list[str] = []          # strips every HTML tag
ALLOWED_ATTRS: dict = {}

# Response model
class SafeResponse(BaseModel):
    original_length: int
    sanitised_text: str
    is_safe: bool
    warnings: list[str]

# Helper: sanitise a raw string
def sanitise(raw: str) -> tuple[str, list[str]]:
    warnings: list[str] = []

    # Sanitises HTML (strip tags, escape entities)
    cleaned = bleach.clean(raw, tags=ALLOWED_TAGS, attributes=ALLOWED_ATTRS, strip=True)
    if cleaned != raw:
        warnings.append("HTML tags or entities were detected and stripped.")

    # Removes null bytes and non-printable control chars (except \t \n \r)
    no_control = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", "", cleaned)
    if no_control != cleaned:
        warnings.append("Non-printable control characters were removed.")

    # Trims surrounding whitespace
    sanitised = no_control.strip()

    return sanitised, warnings

# Endpoint 1 (simple query-parameter greeting)
@app.get("/greet", response_model=SafeResponse, summary="Greet a user safely")
def greet(
    name: str = Query(
        ...,
        min_length=1,
        max_length=100,
        description="The name to greet (HTML/special chars will be sanitised).",
    )
):
    """
    Accepts a `name` query parameter, sanitises it, and returns a safe greeting.

    Try injecting: ?name=<script>alert('xss')</script>Alice
    """
    sanitised, warnings = sanitise(name)

    if not sanitised:
        raise HTTPException(status_code=422, detail="Name is empty after sanitisation.")

    return SafeResponse(
        original_length=len(name),
        sanitised_text=f"Hello, {sanitised}!",
        is_safe=len(warnings) == 0,
        warnings=warnings,
    )

# Endpoint 2 (free-text comment with stricter length cap)
@app.get("/comment", response_model=SafeResponse, summary="Submit a comment safely")
def submit_comment(
    text: str = Query(
        ...,
        min_length=1,
        max_length=500,
        description="Comment body (HTML will be stripped).",
    )
):
    sanitised, warnings = sanitise(text)

    if not sanitised:
        raise HTTPException(
            status_code=422, detail="Comment is empty after sanitisation."
        )

    return SafeResponse(
        original_length=len(text),
        sanitised_text=sanitised,
        is_safe=len(warnings) == 0,
        warnings=warnings,
    )

# Endpoint 3 (Pydantic body validation example) (POST via JSON body)
class UserInput(BaseModel):
    username: str = Field(..., min_length=3, max_length=30, pattern=r"^[a-zA-Z0-9_\-]+$")
    email: str = Field(..., max_length=254)
    message: str = Field(..., min_length=1, max_length=1000)

    @field_validator("email")
    @classmethod
    def validate_email_format(cls, v: str) -> str:
        pattern = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"
        if not re.match(pattern, v):
            raise ValueError("Invalid e-mail format.")
        return v.lower().strip()

    @field_validator("message")
    @classmethod
    def sanitise_message(cls, v: str) -> str:
        sanitised, _ = sanitise(v)
        return sanitised

class UserInputResponse(BaseModel):
    received: UserInput
    warnings: list[str]

@app.post("/submit", response_model=UserInputResponse, summary="Submit validated user data")
def submit(payload: UserInput):
    """
    Accepts a JSON body with username, email, and message.
    Pydantic validators enforce format rules; message is sanitised inline.
    """
    return UserInputResponse(received=payload, warnings=[])