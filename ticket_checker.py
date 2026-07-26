age = int(input("Enter your age: "))

# Store the Boolean value
is_adult = age >= 18

# Display the Boolean
print(f"Is adult: {is_adult}")

# Make a decision using if/else
if is_adult:
    print("Ticket Price: $20.00 (Adult Ticket)")
else:
    print("Ticket Price: $10.00 (Child Ticket)")