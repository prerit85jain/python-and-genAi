class Temperature:
    def to_celsius(self, f):
        return (f - 32) * 5.0 / 9.0

    def to_fahrenheit(self, c):
        return (c * 9.0 / 5.0) + 32


t = Temperature()
print(t.to_fahrenheit(0))