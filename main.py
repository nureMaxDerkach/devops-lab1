import logging

ABSOLUTE_ZERO_C = -273.15

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s"
)


def celsius_to_fahrenheit(temp_c: float) -> float:
    return (temp_c * 9 / 5) + 32


def celsius_to_kelvin(temp_c: float) -> float:
    return temp_c + 273.15


def main() -> None:
    try:
        temp_c = float(input("Enter temperature in Celsius: "))
    except ValueError:
        logging.error("Invalid input: please enter a numeric value.")
        exit(1)

    if temp_c < ABSOLUTE_ZERO_C:
        logging.error("Temperature cannot be below absolute zero (%.2f °C).", ABSOLUTE_ZERO_C)
        exit(1)

    temp_f = celsius_to_fahrenheit(temp_c)
    temp_k = celsius_to_kelvin(temp_c)

    logging.info("Converted %.2f °C successfully.", temp_c)
    print(f"Fahrenheit: {temp_f:.2f} °F")
    print(f"Kelvin: {temp_k:.2f} K")


if __name__ == "__main__":
    main()