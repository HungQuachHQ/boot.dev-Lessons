def number_sum(n: int) -> int:
    if n < 1:
        return 0
    
    sum: int = 0
    for i in range(n + 1):
        sum += i
    return sum