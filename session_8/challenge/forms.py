import re
from django import forms
from django.core.exceptions import ValidationError
from django.utils.html import strip_tags

# Strips HTML and collapses whitespace
def sanitise_text(value: str) -> str:
    stripped = strip_tags(value)    # removes <tag> markup
    collapsed = re.sub(r"\s+", " ", stripped).strip()
    return collapsed

# Example form demonstrating validated, sanitised user input
class ContactForm(forms.Form):
    username = forms.CharField(
        min_length=3,
        max_length=30,
        help_text="3–30 characters: letters, digits, and underscores only.",
    )
    email = forms.EmailField(
        max_length=254,
        help_text="A valid email address.",
    )
    message = forms.CharField(
        min_length=10,
        max_length=2000,
        widget=forms.Textarea(attrs={"rows": 5}),
        help_text="Your message (HTML will be stripped).",
    )

    # Field-level sanitisation
    def clean_username(self) -> str:
        value = self.cleaned_data["username"]
        if not re.fullmatch(r"[a-zA-Z0-9_]+", value):
            raise ValidationError(
                "Username may only contain letters, digits, and underscores."
            )
        return value    # already safe; no HTML risk in restricted charset

    def clean_email(self) -> str:
        return self.cleaned_data["email"].lower().strip()

    def clean_message(self) -> str:
        value = self.cleaned_data["message"]
        sanitised = sanitise_text(value)
        if len(sanitised) < 10:
            raise ValidationError(
                "Message is too short after removing HTML content."
            )
        return sanitised