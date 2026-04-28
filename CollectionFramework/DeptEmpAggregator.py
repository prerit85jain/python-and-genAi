from collections import defaultdict

def group_employees(data):
    dept_dict = defaultdict(list)
    for dept, emp in data:
        dept_dict[dept].append(emp)
    return dict(dept_dict)

print(group_employees([("IT", "Tanuj"), ("HR", "Dhruv"), ("IT", "Aditya")]))