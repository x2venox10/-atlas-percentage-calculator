
def percentage_change(old_value: float, new_value: float) -> float:
    """
    Calculate the percentage change between two values.
    """
    if old_value == 0:
        raise ValueError("Old value cannot be zero.")

    return ((new_value - old_value) / abs(old_value)) * 100


def main():
    old_value = float(input("Enter original value: "))
    new_value = float(input("Enter new value: "))

    result = percentage_change(old_value, new_value)

    print(f"Percentage change: {result:.2f}%")


if __name__ == "__main__":
    main()
