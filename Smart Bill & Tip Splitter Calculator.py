
bill = float(input("enter total bill: "))

friend = int(input("enter total friends: "))

tip_percent = float(input("enter tip percentage: "))

tax = float(input("enter tax persantage: "))


tip_amount = bill * (tip_percent / 100)

tax_amount = bill * 5/100

total_bill = bill + tax + tip_amount

per_person = total_bill / friend

print("\n--- CALCULATION ---")
print("tax_amount:", tax_amount)
print("Tip Amount:", tip_amount)
print("total_bill:", total_bill)
print("friend's Share:", per_person)

budget_check = total_bill <= 3000
print("bill is less than or equal to 3000?:", budget_check)

