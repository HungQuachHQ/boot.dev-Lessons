def divide_list(nums: list[int], divisor: int) -> list[float]:
    divided_list: list[float] = []

    for num in nums:
        num /= divisor
        divided_list.append(num)

    return divided_list