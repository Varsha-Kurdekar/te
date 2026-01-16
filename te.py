import sys

print("Temperature Conversion Program")

if len(sys.argv) == 2:
    celsius = float(sys.argv[1])
else:
    print("No argument provided, using default value")
    celsius = 25
fahrenheit = (celsius * 9 / 5) + 32

print("Celsius Temperature :", celsius)
print("Fahrenheit Temperature :", fahrenheit)