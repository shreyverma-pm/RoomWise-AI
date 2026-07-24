from tools.budget_checker import check_budget


selected_items = [
    {
        "name": "Nordby 3-Seater Fabric Sofa",
        "price": 58000
    },
    {
        "name": "Aspen Coffee Table",
        "price": 15000
    },
    {
        "name": "TV Unit",
        "price": 40000
    }
]


result = check_budget(
    selected_items,
    250000
)


print(result)