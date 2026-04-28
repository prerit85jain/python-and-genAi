production = [120, 95, 130, 80, 105]
target = 100

for day, units in enumerate(production, start=1):
    if units < target:
        print(f"Day {day}: Below target ({units})")
