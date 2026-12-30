def factorial(num: int) -> int:
    if num == 0 or num == 1:
        return 1

    product: int = 1
    for i in range(num, 0, -1):
        product *= i

    return product