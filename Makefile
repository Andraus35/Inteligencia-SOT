PYTHON ?= python3
export UV_CACHE_DIR := $(CURDIR)/.cache/uv
export PRE_COMMIT_HOME := $(CURDIR)/.cache/pre-commit
export MATURITY_TOOL MATURITY_TOOL_SHA MATURITY_CONTRACT MATURITY_CONTRACT_SHA MATURITY_OUTPUT
OWNED_PYTHON = scripts tests .claude/hooks rag/traducao/harness/harness.py rag/traducao/harness/context_bootstrap.py rag/traducao/harness/tests

.PHONY: setup lint typecheck format format-check test test-docker governance score score-check eval-a feedback check maturity-check maturity-assess translation-preflight-check
setup:
	uv sync --locked --group dev
	uv run --frozen pre-commit install
lint:
	uv run --frozen --offline ruff check $(OWNED_PYTHON)
typecheck:
	uv run --frozen --offline mypy
format:
	uv run --frozen --offline ruff format $(OWNED_PYTHON)
format-check:
	uv run --frozen --offline ruff format --check $(OWNED_PYTHON)
test:
	uv run --frozen --offline pytest
test-docker:
	TRANSLATION_TEST_DOCKER=1 uv run --frozen --offline pytest
governance:
	$(PYTHON) -B rag/traducao/harness/harness.py selfcheck
score:
	$(PYTHON) -B scripts/harness_score.py --output docs/harness-score-current.json
score-check:
	$(PYTHON) -B scripts/harness_score.py --min-level 4
eval-a:
	$(PYTHON) -B scripts/harness_eval.py inventory --run-id $(RUN_ID) --docs full --tracks A
	$(PYTHON) -B scripts/harness_eval.py correctness --run-id $(RUN_ID)
feedback: lint governance
	git diff --check
maturity-check:
	uv run --frozen --offline pytest -q tests/test_translation_maturity.py
translation-preflight-check:
	uv run --frozen --offline pytest -q tests/test_translation_run_preflight.py
maturity-assess:
	@: "$${MATURITY_TOOL:?Trusted external evaluator path required}"
	@: "$${MATURITY_TOOL_SHA:?Trusted evaluator SHA required}"
	@: "$${MATURITY_CONTRACT:?Evidence contract path required}"
	@: "$${MATURITY_CONTRACT_SHA:?Trusted contract SHA required}"
	@: "$${MATURITY_OUTPUT:?New report output path required}"
	$(PYTHON) -I "$$MATURITY_TOOL" --tool-sha256 "$$MATURITY_TOOL_SHA" --contract "$$MATURITY_CONTRACT" --contract-sha256 "$$MATURITY_CONTRACT_SHA" --output "$$MATURITY_OUTPUT"
check: document-tools governance context-symmetry progress-check lint typecheck format-check test-docker score-check

.PHONY: context-open context-check context-sync context-symmetry context-seal context-impact
context-open:
	$(PYTHON) -B scripts/context_guard.py open --session $(SESSION)
context-check:
	$(PYTHON) -B scripts/context_guard.py check --session $(SESSION)
context-sync:
	$(PYTHON) -B scripts/context_guard.py sync
context-symmetry:
	$(PYTHON) -B scripts/context_guard.py symmetry
context-seal:
	$(PYTHON) -B scripts/context_impact.py seal
context-impact:
	$(PYTHON) -B scripts/context_impact.py check

.PHONY: progress-check progress-sync resume checkpoint publication-check document-tools
progress-check:
	$(PYTHON) -B scripts/project_progress.py check
progress-sync:
	$(PYTHON) -B scripts/project_progress.py sync
resume:
	@test -n "$(SESSION)" || (echo 'SESSION obrigatoria' >&2; exit 1)
	$(PYTHON) -B scripts/project_progress.py resume --session "$(SESSION)"
checkpoint:
	@test -n "$(SESSION)" || (echo 'SESSION obrigatoria' >&2; exit 1)
	$(PYTHON) -B scripts/project_progress.py checkpoint --session "$(SESSION)"
publication-check:
	$(PYTHON) -B scripts/publication_guard.py check
document-tools:
	$(PYTHON) -B scripts/document_tools.py
