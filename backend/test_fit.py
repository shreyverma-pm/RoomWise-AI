from tools.fit_checker import check_fit


selected_items = [
    {
        "name": "Nordby 3-Seater Fabric Sofa",
        "width_cm": 210,
        "depth_cm": 90
    },
    {
        "name": "Coffee Table",
        "width_cm": 100,
        "depth_cm": 60
    },
    {
        "name": "TV Unit",
        "width_cm": 180,
        "depth_cm": 40
    }
]


result = check_fit(
    room_length=480,
    room_width=360,
    selected_items=selected_items
)


print(result)