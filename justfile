# List commands
_default:
    just --list --unsorted --justfile {{ justfile() }}

# Set up .venv
sync:
    uv sync

# Create a project from a kit: `just new remix mysite ../mysite`
new kit name folder:
    uv run django-new --starter={{ kit }} {{ name }} {{ folder }}

# Create a project from every kit and run their tests
test *ARGS:
    uv run pytest {{ ARGS }}

# Build a kit's zip from the last commit: `just zip remix`
zip kit:
    mkdir -p dist
    git archive --format=zip --output=dist/{{ kit }}.zip HEAD:{{ kit }}

# Lint
lint:
    uv run ruff check .
    uv run ruff format --check .

# Format
fmt:
    uv run ruff check --fix .
    uv run ruff format .

# Lint and test: run before you commit
check: lint test
