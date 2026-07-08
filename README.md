# Playwright Python Portfolio

[![Playwright Tests](https://github.com/LaVieDetoile/playwright-python-portfolio/actions/workflows/playwright-tests.yml/badge.svg)](https://github.com/LaVieDetoile/playwright-python-portfolio/actions/workflows/playwright-tests.yml)

A polished public portfolio project that demonstrates a Senior QA Automation Engineer-style web automation framework using Playwright, Pytest, Python, Poetry, Page Object Model, reusable validators, and GitHub Actions CI.

## Purpose

This repository showcases how I structure maintainable end-to-end UI automation: clean page objects, focused tests, reusable fixtures, readable assertions, test markers, CI reporting, and failure artifacts.

## Public Portfolio Safety Note

This is a personal portfolio repository. It is not related to any employer, client, private repository, internal tool, ticket, report, URL, screenshot, video, or proprietary framework. All code in this repository is written for public demonstration only.

## Why SauceDemo?

[SauceDemo](https://www.saucedemo.com/) is a public practice application designed for UI automation exercises. It is safe for public GitHub, has stable demo credentials, predictable product data, cart behavior, sorting, checkout flows, and error validation scenarios.

## Tech Stack

- Python
- Pytest
- Playwright for Python
- Poetry
- Page Object Model
- Ruff for linting and formatting
- Pytest HTML reports
- GitHub Actions CI
- Screenshots, videos, and traces on failure

## Folder Structure

```text
playwright-python-portfolio/
  pages/                 # Page Object Model classes
  tests/                 # Pytest suites grouped by feature
  utils/
    helpers/             # Waits, data helpers, cleanup placeholders
    validators/          # Reusable assertions
    enums/               # Users and sorting options
  test_results/          # Runtime artifacts, ignored except .gitkeep files
  scripts/               # Utility scripts
  .github/workflows/     # GitHub Actions CI workflow
```

## Setup

Prerequisites:

- Python 3.11+
- Poetry

Install dependencies and browser binaries:

```bash
make install
```

Optional local configuration:

```bash
cp .env.sample .env
```

Do not commit `.env` files.

## Test Execution Commands

```bash
make test        # run all tests
make smoke       # run smoke tests
make regression  # run regression tests
make headed      # run headed browser mode
make report      # generate HTML report
make lint        # run Ruff lint checks
make format      # format and auto-fix lint issues
```

Direct Pytest examples:

```bash
poetry run pytest -m smoke
poetry run pytest tests/checkout/test_checkout.py
poetry run pytest --headed --slowmo 300
```

## CI Explanation

The GitHub Actions workflow runs on pushes, pull requests, and manual dispatch. It:

1. Checks out the repository.
2. Installs Python.
3. Installs Poetry.
4. Installs project dependencies.
5. Installs Playwright Chromium with system dependencies.
6. Runs the Pytest suite.
7. Uploads the HTML report.
8. Uploads screenshots, videos, and traces when failures occur.

## Sample Test Coverage

- Valid login
- Invalid login
- Locked-out user login
- Inventory page loads
- Add item to cart
- Remove item from cart
- Cart badge updates correctly
- Sort products by name A-Z
- Sort products by name Z-A
- Sort products by price low-high
- Sort products by price high-low
- Checkout required field validation
- Successful checkout
- Full end-to-end purchase flow

## Framework Practices

- Page Object Model keeps UI interactions reusable and reduces duplication.
- Fixtures create isolated browser contexts for independent tests.
- Validators separate business assertions from test flow for readability.
- Markers support fast smoke runs and broader regression runs.
- Failure artifacts help debug CI issues quickly.
- CI mirrors local execution so tests are repeatable across environments.
- The framework favors stable `data-test` locators and user-facing assertions.

## Example Bugs These Tests Could Catch

- Valid users cannot log in.
- Locked-out users are incorrectly allowed into the application.
- Login validation messages regress or disappear.
- Inventory products fail to load.
- Cart badge counts become incorrect after add/remove actions.
- Product sorting returns incorrect order.
- Checkout allows missing required fields.
- Checkout cannot complete after valid customer information.
- End-to-end purchase flow breaks between cart, checkout, and confirmation.

## Public Safety Checklist

- No work-related names.
- No employer references.
- No private URLs.
- No credentials or secrets.
- No committed `.env` file.
- No proprietary logic.
- Generated screenshots, videos, traces, and reports are ignored by git.
