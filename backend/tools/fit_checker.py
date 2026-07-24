def check_fit(room_length, room_width, selected_items):
    """
    Tool: Layout/Fit Checker

    Simple heuristic to check whether furniture
    can fit inside the room with circulation space.
    """

    room_area = room_length * room_width

    furniture_area = 0

    for item in selected_items:
        width = item.get("width_cm", 0)
        depth = item.get("depth_cm", 0)

        furniture_area += width * depth

    utilization = furniture_area / room_area

    fits = utilization <= 0.6

    return {
        "room_area_cm2": room_area,
        "furniture_area_cm2": furniture_area,
        "space_utilization": round(utilization * 100, 2),
        "fits": fits,
        "message": (
            "Furniture arrangement leaves enough circulation space."
            if fits
            else "Furniture may overcrowd the room. Consider smaller pieces."
        )
    }