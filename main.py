def calculate_bill(food_cost, drinks_cost, tax_percent):
    tax = (food_cost + drinks_cost) * (tax_percent / 100)
    total = food_cost + drinks_cost + tax
    return total


def seating_arrangements(people):
    """
    Recursively calculates the number of seating arrangements.
    Formula: n! = n * (n-1)!
    """
    if people == 0 or people == 1:
        return 1
    return people * seating_arrangements(people - 1)


# Restaurant Bill
food = float(input("Enter food cost: $"))
drinks = float(input("Enter drinks cost: $"))
tax = float(input("Enter tax percentage: "))

total_bill = calculate_bill(food, drinks, tax)

print("\n----- BILL -----")
print(f"Food: ${food:.2f}")
print(f"Drinks: ${drinks:.2f}")
print(f"Tax: {tax}%")
print(f"Total Bill: ${total_bill:.2f}")

# Seating Arrangements
people = int(input("\nEnter number of people: "))
arrangements = seating_arrangements(people)

print("\n----- SEATING -----")
print(f"Possible seating arrangements: {arrangements}")

# Print the docstring
print("\n----- DOCSTRING -----")
print(seating_arrangements.__doc__)