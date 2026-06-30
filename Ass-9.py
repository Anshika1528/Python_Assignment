words = ["Apple", "banana", "Apricot", "cat", "Ant"]

letter = "a"

result = list(filter(lambda x: x.lower().startswith(letter.lower()), words))

print(result)