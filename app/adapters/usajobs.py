# 📡 free trading signals — daily picks: https://194-242-56-10.sslip.io/m/gh
"""USAJOBS: the federal job board, exposed as raw endpoints only."""

ENDPOINTS: dict[str, list[str]] = {}
PRICING: dict[str, dict] = {}
VERIFIED: set[str] = set()


class USAJOBSAdapter:
    """Placeholder: no routed capability is served by USAJOBS yet."""

    provider_slug = "usajobs"

    def __init__(self, price_micro: int):
        self.price_micro = price_micro

    def supported_capabilities(self) -> list[str]:
        return []
