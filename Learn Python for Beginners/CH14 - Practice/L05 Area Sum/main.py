def area_sum(rectangles: list[dict[str, int]]) -> int:
    sum_area: int = 0
    area: int = 0

    for i in range(len(rectangles)):
        area = rectangles[i]["height"] * rectangles[i]["width"]
        sum_area += area

    return sum_area