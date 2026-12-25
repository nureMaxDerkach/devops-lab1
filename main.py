temp_c = float(input("Enter temperature in Celsius: "))
temp_f = (temp_c * 9 / 5) + 32
temp_k = temp_c + 273.15

print(f"Fahrenheit: {temp_f:.2f} °F")
print(f"Kelvin: {temp_k:.2f} K")