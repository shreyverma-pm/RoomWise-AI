import json
import os
from openai import OpenAI

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))


def _format_utilization(space_utilization):
    if space_utilization is None:
        return 0
    if space_utilization <= 1:
        return round(space_utilization * 100, 1)
    return round(space_utilization, 1)


def _format_product_line(product):
    dimensions = product.get("dimensions", {})
    width = dimensions.get("width")
    depth = dimensions.get("depth")
    height = dimensions.get("height")
    size_parts = [str(value) for value in (width, depth, height) if value is not None]
    size_text = " x ".join(size_parts) + " cm" if size_parts else "dimensions not listed"

    return (
        f"- {product['name']} ({product['category']}) | "
        f"₹{product['price']:,} | {size_text} | style: {product.get('style', 'N/A')}"
    )


def _fallback_item_reason(product, room_type, style, length_cm, width_cm):
    dimensions = product.get("dimensions", {})
    width = dimensions.get("width")
    depth = dimensions.get("depth")
    product_style = product.get("style") or style

    size_note = ""
    if width and depth:
        size_note = f" Its {width} x {depth} cm footprint suits your {length_cm} x {width_cm} cm {room_type.lower()}."

    return (
        f"Chosen for its {product_style.lower()} character and practical {product['category'].lower()} "
        f"role in a {style.lower()} {room_type.lower()} at ₹{product['price']:,}.{size_note}"
    ).strip()


def _fallback_narrative(
    room_type,
    style,
    products,
    budget,
    constraints,
    length_cm,
    width_cm,
    budget_spent,
    remaining_budget,
    space_utilization,
):
    utilization_pct = _format_utilization(space_utilization)
    constraints_text = constraints.strip() if constraints else "your stated requirements"

    explanation = (
        f"This {style.lower()} {room_type.lower()} plan uses {len(products)} catalog pieces tailored to "
        f"{constraints_text}. The room measures {length_cm} x {width_cm} cm, and the selected furniture "
        f"occupies about {utilization_pct}% of the floor area while preserving circulation. "
        f"You allocated ₹{budget:,}; the current selection spends ₹{budget_spent:,}, leaving "
        f"₹{remaining_budget:,} for accessories, lighting, or future upgrades. Each piece aligns with "
        f"the {style.lower()} brief through clean proportions, functional layout, and budget-conscious choices."
    )

    item_rationales = [
        {
            "name": product["name"],
            "reason": _fallback_item_reason(
                product, room_type, style, length_cm, width_cm
            ),
        }
        for product in products
    ]

    return {"explanation": explanation, "item_rationales": item_rationales}


def generate_design_narrative(
    room_type,
    style,
    products,
    budget,
    constraints,
    length_cm,
    width_cm,
    budget_spent,
    remaining_budget,
    space_utilization,
    layout_status,
):
    if not products:
        return {
            "explanation": "No suitable furniture could be selected within the given constraints.",
            "item_rationales": [],
        }

    fallback = _fallback_narrative(
        room_type,
        style,
        products,
        budget,
        constraints,
        length_cm,
        width_cm,
        budget_spent,
        remaining_budget,
        space_utilization,
    )

    if not os.getenv("OPENAI_API_KEY"):
        return fallback

    product_list = "\n".join(_format_product_line(product) for product in products)
    utilization_pct = _format_utilization(space_utilization)

    system_prompt = """
You are RoomWise AI, an expert interior designer.

Return ONLY valid JSON using this schema:

{
  "explanation": "",
  "item_rationales": [
    {"name": "", "reason": ""}
  ]
}

Rules:
1. explanation must be 150 words and summarize why this overall design fits the brief.
2. Reference room size, budget utilization, style direction, and layout/spaciousness.
3. Write one item_rationales entry for every product listed by the user message.
4. Each reason must be one specific sentence tied to that exact product.
5. Mention concrete product traits such as compact footprint, clean lines, storage, ergonomics, or finish.
6. Do NOT use generic templates like "Selected because it matches your style".
7. Do NOT invent products that are not in the provided list.
"""

    user_prompt = f"""
Room Type: {room_type}
Style: {style}
Room Dimensions: {length_cm} cm x {width_cm} cm
Budget: ₹{budget:,}
Spent: ₹{budget_spent:,}
Remaining: ₹{remaining_budget:,}
Customer Requirements: {constraints or "None specified"}
Layout Status: {layout_status}
Space Utilization: {utilization_pct}%

Selected Products:
{product_list}
"""

    try:
        response = client.chat.completions.create(
            model="gpt-4.1-mini",
            temperature=0.4,
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        )

        parsed = json.loads(response.choices[0].message.content)
        explanation = (parsed.get("explanation") or "").strip()
        item_rationales = parsed.get("item_rationales") or []

        if not explanation:
            return fallback

        return {
            "explanation": explanation,
            "item_rationales": item_rationales,
        }
    except Exception:
        return fallback


def get_ai_explanation(
    room_type,
    style,
    products,
    budget,
    constraints,
    length_cm=400,
    width_cm=350,
    budget_spent=0,
    remaining_budget=0,
    space_utilization=0,
    layout_status="",
):
    narrative = generate_design_narrative(
        room_type=room_type,
        style=style,
        products=products,
        budget=budget,
        constraints=constraints,
        length_cm=length_cm,
        width_cm=width_cm,
        budget_spent=budget_spent,
        remaining_budget=remaining_budget,
        space_utilization=space_utilization,
        layout_status=layout_status,
    )
    return narrative["explanation"]
