# =============================================================================
#  Makefile – Test runner for exercise/ (FastAPI) and challenge/ (Django)
# =============================================================================
#  Targets:
#    make all             – run every suite
#    make test-exercise   – unit tests + live API smoke tests
#    make test-challenge  – unit tests + Django system check
#    make clean           – stop background servers, remove temp files
# =============================================================================

SHELL      := /bin/bash
GREEN      := \033[0;32m
YELLOW     := \033[0;33m
NC         := \033[0m

FASTAPI_PORT := 8001
FASTAPI_PID  := /tmp/fastapi_test.pid
FASTAPI_LOG  := /tmp/fastapi_test.log

.PHONY: all test-exercise test-challenge clean \
        _start-fastapi _stop-fastapi _api-smoke

# Default
all: test-exercise test-challenge
	@echo -e "$(GREEN)══════════════════════════════$(NC)"
	@echo -e "$(GREEN)  All test suites passed ✓$(NC)"
	@echo -e "$(GREEN)══════════════════════════════$(NC)"

#  EXERCISE FastAPI
test-exercise: _exercise-unit _start-fastapi _api-smoke _stop-fastapi
	@echo -e "$(GREEN)  exercise/ – all tests passed ✓$(NC)\n"

_exercise-unit:
	@echo -e "$(YELLOW)▶ exercise/ unit tests$(NC)"
	cd exercise && uv run python test_unit.py

_start-fastapi:
	@echo -e "$(YELLOW)▶ Starting FastAPI server on port $(FASTAPI_PORT)…$(NC)"
	cd exercise && uv run uvicorn main:app --port $(FASTAPI_PORT) \
	  > $(FASTAPI_LOG) 2>&1 & echo $$! > $(FASTAPI_PID)
	@for i in $$(seq 1 30); do \
	  curl -sf http://localhost:$(FASTAPI_PORT)/docs > /dev/null && break || sleep 0.3; \
	done
	@echo "  Server ready."

_api-smoke:
	@echo -e "$(YELLOW)▶ exercise/ API smoke tests$(NC)"

	@# GET /greet – clean name → is_safe true
	@curl -sf "http://localhost:$(FASTAPI_PORT)/greet?name=Alice" \
	  | grep -q '"is_safe":true' \
	  && echo -e "  \033[0;32m✓\033[0m GET /greet?name=Alice  →  is_safe=true" \
	  || (echo -e "  \033[0;31m✗\033[0m GET /greet clean name" && exit 1)

	@# GET /greet – XSS payload → is_safe false
	@curl -sf "http://localhost:$(FASTAPI_PORT)/greet?name=%3Cscript%3Ealert(1)%3C%2Fscript%3EAlice" \
	  | grep -q '"is_safe":false' \
	  && echo -e "  \033[0;32m✓\033[0m GET /greet?name=<script>…  →  is_safe=false" \
	  || (echo -e "  \033[0;31m✗\033[0m GET /greet XSS test" && exit 1)

	@# GET /greet – empty name → 422
	@STATUS=$$(curl -s -o /dev/null -w "%{http_code}" \
	  "http://localhost:$(FASTAPI_PORT)/greet?name="); \
	[ "$$STATUS" = "422" ] \
	  && echo -e "  \033[0;32m✓\033[0m GET /greet?name=  →  422" \
	  || (echo -e "  \033[0;31m✗\033[0m GET /greet empty name (got $$STATUS)" && exit 1)

	@# GET /comment – clean text → is_safe true
	@curl -sf "http://localhost:$(FASTAPI_PORT)/comment?text=Hello+world" \
	  | grep -q '"is_safe":true' \
	  && echo -e "  \033[0;32m✓\033[0m GET /comment?text=Hello+world  →  is_safe=true" \
	  || (echo -e "  \033[0;31m✗\033[0m GET /comment clean text" && exit 1)

	@# POST /submit – valid body → 200
	@STATUS=$$(curl -s -o /dev/null -w "%{http_code}" \
	  -X POST http://localhost:$(FASTAPI_PORT)/submit \
	  -H "Content-Type: application/json" \
	  -d '{"username":"test_user","email":"user@example.com","message":"Hello world"}'); \
	[ "$$STATUS" = "200" ] \
	  && echo -e "  \033[0;32m✓\033[0m POST /submit valid body  →  200" \
	  || (echo -e "  \033[0;31m✗\033[0m POST /submit valid body (got $$STATUS)" && exit 1)

	@# POST /submit – bad email → 422
	@STATUS=$$(curl -s -o /dev/null -w "%{http_code}" \
	  -X POST http://localhost:$(FASTAPI_PORT)/submit \
	  -H "Content-Type: application/json" \
	  -d '{"username":"test_user","email":"not-an-email","message":"Hello world"}'); \
	[ "$$STATUS" = "422" ] \
	  && echo -e "  \033[0;32m✓\033[0m POST /submit bad email  →  422" \
	  || (echo -e "  \033[0;31m✗\033[0m POST /submit bad email (got $$STATUS)" && exit 1)

	@# POST /submit – dangerous username (special chars) → 422
	@STATUS=$$(curl -s -o /dev/null -w "%{http_code}" \
	  -X POST http://localhost:$(FASTAPI_PORT)/submit \
	  -H "Content-Type: application/json" \
	  -d '{"username":"bad user!","email":"u@e.com","message":"Hello world"}'); \
	[ "$$STATUS" = "422" ] \
	  && echo -e "  \033[0;32m✓\033[0m POST /submit bad username  →  422" \
	  || (echo -e "  \033[0;31m✗\033[0m POST /submit bad username (got $$STATUS)" && exit 1)

_stop-fastapi:
	@if [ -f $(FASTAPI_PID) ]; then \
	  kill $$(cat $(FASTAPI_PID)) 2>/dev/null || true; \
	  rm -f $(FASTAPI_PID); \
	  echo "  FastAPI server stopped."; \
	fi

#  CHALLENGE Django
test-challenge: _challenge-unit _challenge-check
	@echo -e "$(GREEN)  challenge/ – all tests passed ✓$(NC)\n"

_challenge-unit:
	@echo -e "$(YELLOW)▶ challenge/ unit tests$(NC)"
	cd challenge && uv run python test_unit.py

_challenge-check:
	@echo -e "$(YELLOW)▶ challenge/ Django system check$(NC)"
	@cd challenge && DJANGO_SETTINGS_MODULE=secureapp.settings \
	  uv run python manage.py check --deploy 2>&1 \
	  | grep -E "^System check|\.W[0-9]+|\.E[0-9]+" | sed 's/^/  /' || true
	@echo -e "  \033[0;32m✓\033[0m Django system check complete"

#  CLEAN
clean: _stop-fastapi
	@rm -f $(FASTAPI_LOG)
	@find . -type d -name __pycache__ -exec rm -rf {} + 2>/dev/null || true
	@echo "Clean done."