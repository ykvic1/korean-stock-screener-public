"""Validate a documented review; this cannot establish legal permission itself."""
import json
import os
from datetime import date, datetime, timezone

FIELDS = {"code", "name", "market", "rank", "score", "areas", "short_term"}
SCOPES = {"issuer_catalog", "market_history", "regular_close", "actual_money",
          "financial_filings", "valuation_inputs", "score_adjustments", "short_term"}
DESTINATION = "ykvic1/korean-stock-screener-public"

def check(record, destination, today, history=False):
    if (not isinstance(record, dict) or record.get("approved") is not True
        or destination != DESTINATION or record.get("destination") != destination
        or record.get("model") != "v3-stable-r1e-operational-research"):
        raise ValueError("Public review or destination not approved")
    allowed = FIELDS | ({"history"} if history else set())
    scopes = SCOPES | ({"rank_history"} if history else set())
    fields = record.get("fields")
    if not isinstance(fields, list) or not all(isinstance(x, str) for x in fields) or set(fields) != allowed or len(fields) != len(allowed):
        raise ValueError("Public fields do not match reviewed scope")
    scope = record.get("sources")
    if not isinstance(scope, dict) or set(scope) != scopes:
        raise ValueError("Incomplete source review")
    for item in scope.values():
        if not isinstance(item, dict) or item.get("public_derived_outputs_allowed") is not True:
            raise ValueError("Source terms not confirmed")
        providers = item.get("providers")
        reference = item.get("reference")
        if (not isinstance(providers, list) or not providers or
            not all(isinstance(p, str) and p.strip() for p in providers) or
            not isinstance(reference, str) or not reference.strip()):
            raise ValueError("Missing provider or documentary reference")
        try:
            expires = date.fromisoformat(item["review_until"])
        except (KeyError, TypeError, ValueError):
            raise ValueError("Missing review expiry") from None
        if expires < today:
            raise ValueError("Source review expired")
    return True

if __name__ == "__main__":
    try:
        check(json.loads(os.environ.get("RIGHTS_JSON", "")),
              os.environ.get("GITHUB_REPOSITORY"), datetime.now(timezone.utc).date(),
              os.environ.get("PUBLIC_HISTORY") == "true")
    except (ValueError, TypeError):
        raise SystemExit("Publication blocked: source rights review missing, incomplete or expired")
