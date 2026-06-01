from django.contrib import messages
from django.http import HttpRequest, HttpResponse, HttpResponseNotAllowed
from django.shortcuts import render, redirect
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.http import require_http_methods

from .forms import ContactForm

@csrf_protect                           # Enforces CSRF token check on POST
@require_http_methods(["GET", "POST"])  # Rejects PUT/DELETE/PATCH etc.
def contact(request: HttpRequest) -> HttpResponse:
    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            # Cleaned data is already validated & sanitised by the form.
            username = form.cleaned_data["username"]
            email    = form.cleaned_data["email"]
            message  = form.cleaned_data["message"]

            # Persists via ORM (parameterised; safe from SQL injection) ──
            # Uncomment once a Message model exists:
            # Message.objects.create(username=username, email=email, body=message)

            # Avoid storing raw user input in the session; use the messages
            # framework which escapes output automatically in templates.
            messages.success(
                request,
                f"Thanks {username}, your message has been received!",
            )
            return redirect("contact")   # PRG (redirects after POST)

        # Form invalid: re-renders with errors (no redirect)
    else:
        form = ContactForm()

    return render(request, "core/contact.html", {"form": form})

@require_http_methods(["GET"])
def home(request: HttpRequest) -> HttpResponse:
    return render(request, "core/home.html")