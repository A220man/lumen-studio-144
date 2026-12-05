# Product development plan

Each round completes one feature or repair. Future items are planned, not implemented claims.

## Current round

feat-001-basic-api

## Roadmap

### feat-001-basic-api — Basic FastAPI health and info endpoint

Status: in_progress

Acceptance:
- GET /api/health returns JSON with status and version
- GET /api/info returns product name and description

Implementation: `app/main.py`, `app/__init__.py`

Tests: `tests/test_basic_api.py`

