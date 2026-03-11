print("Discount calculator (10% off with code SAVE10)")

cost_input = input("Enter original cost: ").strip()
code_input = input("Enter discount code: ").strip().upper()

try:
    cost = float(cost_input)
except ValueError:
    print("Invalid cost. Please enter a number.")
else:
    discount_rate = 0.10 if code_input == "SAVE10" else 0.0
    discount_amount = cost * discount_rate
    final_total = cost - discount_amount

    print(f"Original: {cost:.2f}")
    print(f"Discount: {discount_amount:.2f}")
    print(f"Total: {final_total:.2f}")
