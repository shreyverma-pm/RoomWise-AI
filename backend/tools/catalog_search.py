import sqlite3
from pathlib import Path

DATABASE_PATH = Path(__file__).parent.parent / "database" / "interior_company_catalog.db"

SELECT_COLUMNS = """
    SELECT
        item_id,
        name,
        category,
        price_inr,
        width_cm,
        depth_cm,
        height_cm,
        style_tags,
        color_finish
    FROM catalog
"""

BASE_FILTERS = "in_stock = 1 AND price_inr IS NOT NULL"


def _rows_to_results(products):
    results = []
    for product in products:
        results.append(
            {
                "item_id": product[0],
                "name": product[1],
                "category": product[2],
                "price": product[3],
                "dimensions": {
                    "width": product[4],
                    "depth": product[5],
                    "height": product[6],
                },
                "style": product[7],
                "finish": product[8],
            }
        )
    return results


def _run_query(cursor, filters, parameters, limit=5):
    query = f"{SELECT_COLUMNS} WHERE {' AND '.join(filters)} LIMIT ?"
    cursor.execute(query, [*parameters, limit])
    return cursor.fetchall()


def search_catalog(category=None, style=None, room_type=None, max_price=None):
    """
    Tool: Catalog Search

    Searches real products from the SQLite catalog with case-insensitive
    matching and fallback strategies when strict filters return no results.
    """

    connection = sqlite3.connect(DATABASE_PATH)
    cursor = connection.cursor()

    def build_filters(include_style=True, include_room_type=True, include_category=True):
        filters = [BASE_FILTERS]
        parameters = []

        if include_category and category:
            filters.append("category = ?")
            parameters.append(category)

        if include_room_type and room_type:
            filters.append("LOWER(room_types) LIKE LOWER(?)")
            parameters.append(f"%{room_type}%")

        if include_style and style:
            filters.append("LOWER(style_tags) LIKE LOWER(?)")
            parameters.append(f"%{style}%")

        if max_price:
            filters.append("price_inr <= ?")
            parameters.append(max_price)

        return filters, parameters

    products = []

    # Strategy 1: strict match on room_type and style (when both are provided)
    if room_type and style:
        filters, parameters = build_filters(
            include_style=True,
            include_room_type=True,
            include_category=True,
        )
        products = _run_query(cursor, filters, parameters)

        # Fallback 1: room_type only, ignore style
        if not products:
            filters, parameters = build_filters(
                include_style=False,
                include_room_type=True,
                include_category=True,
            )
            products = _run_query(cursor, filters, parameters)
    else:
        filters, parameters = build_filters(
            include_style=bool(style),
            include_room_type=bool(room_type),
            include_category=True,
        )
        products = _run_query(cursor, filters, parameters)

        if not products and room_type and style is None:
            filters, parameters = build_filters(
                include_style=False,
                include_room_type=True,
                include_category=True,
            )
            products = _run_query(cursor, filters, parameters)

    # Fallback 2: category-only search (e.g. Bed, Wardrobe, Side Table)
    if not products and category:
        filters = [BASE_FILTERS, "category = ?"]
        parameters = [category]
        if max_price:
            filters.append("price_inr <= ?")
            parameters.append(max_price)
        products = _run_query(cursor, filters, parameters)

    connection.close()
    return _rows_to_results(products)
