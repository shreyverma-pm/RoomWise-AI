from tools.catalog_search import search_catalog


products = search_catalog(
    category="Sofa",
    style="Scandinavian",
    max_price=60000
)


for product in products:
    print(product)