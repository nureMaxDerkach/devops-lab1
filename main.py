import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)

try:
    temp_c = float(input("Enter temperature in Celsius: "))
except ValueError:
    logging.error("Invalid input: please enter a numeric value.")
    exit(1)

temp_f = (temp_c * 9 / 5) + 32
temp_k = temp_c + 273.15

logging.info("Converted %.2f °C successfully.", temp_c)
print(f"Fahrenheit: {temp_f:.2f} °F")
print(f"Kelvin: {temp_k:.2f} K")