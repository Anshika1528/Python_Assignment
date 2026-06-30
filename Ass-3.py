def second_largest(lst):
    unique = list(set(lst))

    if len(unique) < 2:
        return "No second largest number"

    unique.sort()
    return unique[-2]

numbers = [12, 45, 67, 89, 67, 90]
print(second_largest(numbers))