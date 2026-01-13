# MiniAPI3 – Python API Testing Framework
This is ightweight Python API testing framework built on top of `pytest`.

## Context & Disclaimer
This mini-framework was developed as part of a Python course and addresses one of the final course assignments.

While the initial idea and high-level project structure were provided by the course, a significant part of the implementation was developed independently.  
This includes the design and implementation of features such as:

- advanced and colorized logging
- multi-environment test execution
- request retry logic
- per-test timeouts
- base client abstraction
- execution time measurement
- multi-layer consistency testing

These solutions reflect individual study, experimentation, and applied best practices beyond the original course requirements.

## Key Features

-  Clear layered structure (clients / tests / core / utils)
-  Advanced logging:
                    - colorized console output
                    - separate error log file
                    - automatic log rotation
- Multi-environment support (`--env=DEV | QA | PROD`)
- Global request header injection (`X-Framework: MiniAPI3`)
- Per-test timeout support (`@pytest.mark.timeout`)
- Request-level retry logic for transient errors
- Execution time measurement for API calls
- Multi-layer consistency tests (user → posts → comments)
- JSON schema validation for API objects

## Project Structure

src/
├── clients/
│ ├── base_client.py
│ ├── users_client.py
│ ├── posts_client.py
│ ├── comments_client.py
│ └── albums_client.py
├── core/
│ ├── logger.py
│ └── config_loader.py
├── utils/
│ ├── validators.py
│ └── decorators.py
tests/
├── posts/
├── users/
├── albums/
├── consistency/
└── conftest.py
config/
└── config.ini

## Running tests
Run tests against a specific environment: pytest --env=DEV -v
Run all tests: pytest -v
Run only consistency tests: pytest -m consistency -v
Run a specific test folder: pytest tests/albums -v

## Per-Test Timeout
@pytest.mark.timeout(2)
def test_slow_endpoint():
    ...
If the execution time exceeds the declared timeout:
 - the test fails
 - an ERROR is logged to errors.log
