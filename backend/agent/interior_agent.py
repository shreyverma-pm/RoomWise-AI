from tools.catalog_search import search_catalog
from tools.budget_checker import check_budget
from tools.fit_checker import check_fit
from agent.ai_assistant import generate_design_narrative

STORAGE_CATEGORIES = ["Wardrobe", "Cabinet", "Chest of Drawers", "Storage"]
STORAGE_TRIGGER_CATEGORIES = {"storage", "wardrobe", "bookshelf"}


def _storage_mentioned(constraints, must_haves):
    if constraints and "storage" in constraints.lower():
        return True
    return any("storage" in str(item).lower() for item in (must_haves or []))


def _categories_for_item(item_category, room_type, constraints, must_haves):
    normalized = str(item_category).lower()

    # Priority mapping for kitchen spaces
    if room_type and room_type.lower() == "kitchen":
        return ["Cabinet", "Dining Table", "Bar Stool", "Storage"]

    if normalized == "storage" or (
        _storage_mentioned(constraints, must_haves)
        and normalized in STORAGE_TRIGGER_CATEGORIES
    ):
        return STORAGE_CATEGORIES

    return [item_category]


def _search_products(item_category, room_type, style, max_price, constraints, must_haves):
    categories = _categories_for_item(item_category, room_type, constraints, must_haves)

    for category in categories:
        # 1st try: strict search with room_type
        products = search_catalog(
            category=category,
            style=style,
            room_type=room_type,
            max_price=max_price,
        )
        # Fallback: search catalog without strict room_type constraint
        if not products:
            products = search_catalog(
                category=category,
                style=style,
                room_type=None,
                max_price=max_price,
            )
        if products:
            return products

    return []


def generate_design_plan(
    room_type,
    length_cm,
    width_cm,
    budget,
    style,
    must_haves,
    constraints,
):
    selected_items = []
    trade_offs = []

    # Step 1: Search catalog
    for item_category in must_haves:
        products = _search_products(
            item_category=item_category,
            room_type=room_type,
            style=style,
            max_price=80000,
            constraints=constraints,
            must_haves=must_haves,
        )

        # Pick the first product that isn't already in selected_items
        for prod in products:
            if not any(selected["name"] == prod["name"] for selected in selected_items):
                selected_items.append(prod)
                break

    # Step 2: Budget check
    budget_result = check_budget(selected_items, budget)

    # Step 3: Re-plan if over budget
    if not budget_result["within_budget"]:
        selected_items = []

        for item_category in must_haves:
            products = _search_products(
                item_category=item_category,
                room_type=room_type,
                style=style,
                max_price=None,
                constraints=constraints,
                must_haves=must_haves,
            )

            if products:
                cheapest_product = sorted(products, key=lambda x: x["price"])[0]
                current_total = sum(item["price"] for item in selected_items)

                if current_total + cheapest_product["price"] <= budget:
                    selected_items.append(cheapest_product)
                else:
                    trade_offs.append(
                        {
                            "removed_requirement": item_category,
                            "reason": (
                                f"{cheapest_product['name']} costs "
                                f"₹{cheapest_product['price']:,} and exceeds remaining budget."
                            ),
                        }
                    )

        budget_result = check_budget(selected_items, budget)

   # Step 4: Fit check & Narrative Generation
    if not selected_items:
        # Custom explanation for impossible budget / no matching items
        explanation = (
            f"The provided budget of ₹{budget:,} is insufficient for a {style} {room_type}. "
            f"In our catalog, essential {room_type} items (such as beds and wardrobes) start at higher price points. "
            f"To achieve a complete setup, we recommend increasing your budget to at least ₹60,000–₹80,000 "
            f"or choosing standard non-luxury items."
        )
        fit_result = {"space_utilization": 0, "message": "No furniture to arrange."}
        rationale_by_name = {}
    else:
        fit_items = []
        for item in selected_items:
            dims = item.get("dimensions") or {}
            fit_items.append(
                {
                    "name": item["name"],
                    "width_cm": dims.get("width") or 0,
                    "depth_cm": dims.get("depth") or 0,
                }
            )

        fit_result = check_fit(length_cm, width_cm, fit_items)

        narrative = generate_design_narrative(
            room_type=room_type,
            style=style,
            products=selected_items,
            budget=budget,
            constraints=constraints,
            length_cm=length_cm,
            width_cm=width_cm,
            budget_spent=budget_result["total_spent"],
            remaining_budget=budget_result["remaining_budget"],
            space_utilization=fit_result["space_utilization"],
            layout_status=fit_result["message"],
        )

        rationale_by_name = {
            entry["name"]: entry["reason"]
            for entry in narrative.get("item_rationales", [])
            if entry.get("name") and entry.get("reason")
        }

        explanation = narrative.get("explanation") or (
            f"Selected a curated set of {len(selected_items)} item(s) tailored for a "
            f"{style.lower()} {room_type.lower()}. The total design comes to ₹{budget_result['total_spent']:,}, "
            f"leaving ₹{budget_result['remaining_budget']:,} remaining in your budget."
        )

    # Step 5: Structured AI Response
    return {
        "room_details": {
            "room_type": room_type,
            "dimensions": f"{length_cm} cm x {width_cm} cm",
            "style": style,
            "budget": budget,
            "constraints": constraints,
        },
        "recommended_products": [
            {
                "name": item["name"],
                "category": item["category"],
                "price": item["price"],
                "reason": rationale_by_name.get(
                    item["name"],
                    f"Selected {item['name']} to support a {style.lower()} {room_type.lower()} within your room size and budget.",
                ),
            }
            for item in selected_items
        ],
        "budget_summary": {
            "total_budget": budget,
            "spent": budget_result["total_spent"],
            "remaining": budget_result["remaining_budget"],
        },
        "layout_analysis": {
            "space_utilization": fit_result["space_utilization"],
            "status": fit_result["message"],
        },
        "trade_offs": trade_offs,
        "explanation": explanation,
        "rationale": explanation,
        "ai_explanation": explanation,
    }
