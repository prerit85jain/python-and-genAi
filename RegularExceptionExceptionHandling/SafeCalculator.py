def safe_divide(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Error: Division by zero."
    except TypeError:
        return "Error: Invalid input type."

print(safe_divide(10, 'a'))
print(safe_divide(10, 0))
print(safe_divide(10, 2))
