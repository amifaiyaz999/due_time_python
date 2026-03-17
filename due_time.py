bill_amount = int(input("Enter the bill amount"))
amount_paid = int(input("The amount you paid"))

# Calculate the change due to the customer
change_due =abs(amount_paid - bill_amount)
# Output the result
if change_due > 0:
    print(f"you should give shopkeeper: ${change_due}")
elif change_due < 0:
    print(f"shopkeppershould give you: ${change_due}")
else:
    print("No change is due.")