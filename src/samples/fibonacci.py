def fibonacci(n):
    assert isinstance(n, int), f"Not an int: {n}"
    assert n >= 0, f"Negative value: {n}"

    if n <= 1:
        return n
    else:
        a, b = 0, 1
        for i in range(2, n + 1):
            a, b = b, (a + b)
        return b
