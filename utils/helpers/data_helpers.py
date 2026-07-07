from __future__ import annotations

from dataclasses import dataclass
from datetime import UTC, datetime
from uuid import uuid4


@dataclass(frozen=True)
class CheckoutCustomer:
    first_name: str
    last_name: str
    postal_code: str


def default_checkout_customer() -> CheckoutCustomer:
    return CheckoutCustomer(first_name="Laura", last_name="Portfolio", postal_code="10001")


def unique_run_id(prefix: str = "run") -> str:
    timestamp = datetime.now(UTC).strftime("%Y%m%d%H%M%S")
    return f"{prefix}-{timestamp}-{uuid4().hex[:8]}"


def cleanup_downloaded_artifacts() -> None:
    """Placeholder for suites that create downloadable artifacts.

    SauceDemo tests do not create server-side data. Keeping this helper documents
    where cleanup belongs in a larger framework without adding unsafe behavior.
    """
