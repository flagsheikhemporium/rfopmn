# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""USAspending.gov: the federal award ledger, exposed as raw endpoints only."""

ENDPOINTS: dict[str, list[str]] = {}
PRICING: dict[str, dict] = {}
VERIFIED: set[str] = set()


class USAspendingAdapter:
    """Placeholder: no routed capability is served by USAspending yet."""

    provider_slug = "usaspending"

    def __init__(self, price_micro: int):
        self.price_micro = price_micro

    def supported_capabilities(self) -> list[str]:
        return []
