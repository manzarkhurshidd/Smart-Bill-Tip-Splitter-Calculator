
bill = float(input("enter total bill: "))

friend = int(input("enter total friends: "))

tip_percent = float(input("enter tip percentage: "))


tax = bill * 5/100
tip_amount = bill * (tip_percent / 100)


total_bill = bill + tax + tip_amount

per_person = total_bill / friend

print("\n--- CALCULATION ---")
print("tax (5%): ", tax)
print("Tip Amount:", tip_amount)
print("Total Bill (with Tax & Tip):", total_bill)
print("friend's Share:", per_person)

budget_check = total_bill <= 3000
print("Kya yeh bill 3000 se kam ya barabar hai?:", budget_check)

