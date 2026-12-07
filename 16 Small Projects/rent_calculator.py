# Project Descriptions:
"""
1) Why is rent calculator?
-> Actualy I am student, stay in hostel with my friend.
-> it's simple calculators, where we input our expence. like - hostel fees, foods cost. eletricity bills.
-> and this calculator calculate our bills for each person.
"""

# Project Workfollow:
"""
1) Inpusts -
-> Hostel Fees
-> Foods Costs
-> Electricity Usage As a Unit
-> Rate of Per Units
-> Share Expense

2) Outputs -
-> Total Expense
-> Per Head Total Expense

"""

# Rent Calculator -
hostel_fees = int(input("Enter Hoste Fees: "))
food_cost = int(input("Enter Food Cost: "))
electricity_usage = int(input("Enter Total Unit Of Electricity: "))
unit_rate = int(input("Enter Electricity Rate: "))
share_expense = int(input("Enter Share expense (How Many Members Lived): "))

# Calculate Electricity Bills -
electricity_bills = electricity_usage * unit_rate

# Calculate Total Expense -
total = (hostel_fees + food_cost + electricity_bills)

# Calculate Per Head Total Expense -
per_head = (total / share_expense)

# Print Outputs -
print("Total Expense:",total)
print("Per Head Total Expense:",per_head)

