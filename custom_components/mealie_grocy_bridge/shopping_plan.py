"""Pure planning logic for the Grocy shopping list transfer (no HA imports)."""

from __future__ import annotations

from dataclasses import dataclass, field
import math
import re
import unicodedata


def normalize_item_name(value) -> str:
    """Normalize names for duplicate detection (case, accents, punctuation)."""
    text = unicodedata.normalize("NFD", str(value or ""))
    text = "".join(char for char in text if unicodedata.category(char) != "Mn")
    return re.sub(r"[^a-z0-9]+", " ", text.lower()).strip()


def format_amount(amount) -> str:
    """Format Grocy amounts without trailing zeros."""
    try:
        number = float(amount)
    except (TypeError, ValueError):
        return "1"
    if number <= 0:
        return "1"
    return f"{number:.2f}".rstrip("0").rstrip(".")


def purchase_factor(product_id, purchase_id, stock_id, conversions) -> float:
    """Stock units per purchase unit from the product's Grocy conversions (0 if unknown)."""
    for conv in conversions or []:
        if not isinstance(conv, dict) or str(conv.get("product_id")) != str(product_id):
            continue
        pair = (str(conv.get("from_qu_id")), str(conv.get("to_qu_id")))
        try:
            factor = float(conv.get("factor"))
        except (TypeError, ValueError):
            continue
        if factor <= 0:
            continue
        if pair == (str(purchase_id), str(stock_id)):
            return factor
        if pair == (str(stock_id), str(purchase_id)):
            return 1 / factor
    return 0


def resolve_amount(item, product, conversions):
    """Return (amount, unit_id) for the to-do entry.

    Grocy keeps shopping list amounts in the stock unit (e.g. g, ml). With a
    conversion they are rounded up to whole purchase units; without one the
    stock unit is shown, so grams are never labelled as pieces.
    """
    amount = item.get("amount")
    if not product:
        return amount, item.get("qu_id")
    purchase_id = product.get("qu_id_purchase")
    stock_id = product.get("qu_id_stock")
    if purchase_id and stock_id and str(purchase_id) != str(stock_id):
        factor = purchase_factor(product.get("id"), purchase_id, stock_id, conversions)
        if factor:
            try:
                return max(1, math.ceil(float(amount) / factor - 1e-9)), purchase_id
            except (TypeError, ValueError):
                return amount, stock_id
    return amount, stock_id or item.get("qu_id") or purchase_id


@dataclass
class PlannedTransfer:
    """One Grocy shopping list entry and what to do with it."""

    grocy_id: int
    name: str
    description: str
    already_on_list: bool


@dataclass
class TransferPlan:
    """Result of comparing the Grocy list with the to-do list."""

    transfers: list[PlannedTransfer] = field(default_factory=list)
    unresolved: list[str] = field(default_factory=list)


def plan_transfer(shopping_items, products, quantity_units, existing_names, conversions=None) -> TransferPlan:
    """Decide which Grocy entries to add and which are already on the list.

    Pure function so it can be unit tested without Home Assistant.
    """
    product_map = {str(p.get("id")): p for p in products or [] if isinstance(p, dict)}
    unit_map = {
        str(u.get("id")): str(u.get("name") or "").strip()
        for u in quantity_units or []
        if isinstance(u, dict)
    }
    seen = {normalize_item_name(name) for name in existing_names if name}
    plan = TransferPlan()

    for item in shopping_items or []:
        if not isinstance(item, dict):
            continue
        if str(item.get("done") or "0") not in ("0", "", "False", "false"):
            continue

        product = product_map.get(str(item.get("product_id"))) if item.get("product_id") else None
        name = str((product or {}).get("name") or item.get("note") or "").strip()
        if not name:
            plan.unresolved.append(f"Grocy-Eintrag {item.get('id')}: kein Produktname")
            continue

        raw_amount, unit_id = resolve_amount(item, product, conversions)
        unit = unit_map.get(str(unit_id), "") if unit_id else ""
        amount = format_amount(raw_amount)
        description = f"{amount} {unit} für Grocy" if unit else f"{amount}x für Grocy"
        if product and item.get("note"):
            description = f"{description} ({str(item['note']).strip()})"

        normalized = normalize_item_name(name)
        plan.transfers.append(
            PlannedTransfer(
                grocy_id=int(item["id"]),
                name=name,
                description=description,
                already_on_list=normalized in seen,
            )
        )
        seen.add(normalized)

    return plan
