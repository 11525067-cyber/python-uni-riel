def safe_average(values: list) -> float | str:
    if len(values) == 0:   # guard for empty list
        return "No data"

    total = 0
    for v in values:       # accumulator loop
        total += v

    avg = total / len(values)
    return avg


print(f"{safe_average([3.0, 5.0, 4.0]):.2f}")
print(f"{safe_average([])}")
print(f"{safe_average([7.5]):.2f}")