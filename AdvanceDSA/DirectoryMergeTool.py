dict1 = {"A": 5, "B": 10}
dict2 = {"A": 3, "C": 8}

merged = {key: dict1.get(key, 0) + dict2.get(key, 0) for key in set(dict1) | set(dict2)}
print(merged)
