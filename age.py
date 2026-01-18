"""
Simple age validator and even/odd checker.

- Accepts input from the user.
- Validates that the input is a whole number in a realistic range (0-130).
- If valid, reports whether the age is even or odd.
- If invalid, shows an appropriate error message.
"""

def parse_age(age_str):
    """Parse and validate the age string.
    Returns (age:int, None) on success or (None, error_message) on failure.
    """
    age_str = age_str.strip()
    if age_str == "":
        return None, "No input provided."

    try:
        val = float(age_str)
    except ValueError:
        return None, "Input is not a number."

    if not val.is_integer():
        return None, "Age must be a whole number (no decimals)."

    age = int(val)
    if age < 0:
        return None, "Age cannot be negative."
    if age > 130:
        return None, "Age is unrealistically large."

    return age, None

def even_or_odd(age):
    """Return 'even' or 'odd' for a non-negative integer age."""
    return "even" if age % 2 == 0 else "odd"

def main():
    user_input = input("Enter your age: ")
    age, error = parse_age(user_input)

    if error:
        print("Invalid age:", error)
        return

    print(f"Valid age entered: {age}")
    print(f"The age {age} is {even_or_odd(age)}.")

if __name__ == "__main__":
    main()