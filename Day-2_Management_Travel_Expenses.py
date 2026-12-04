##Managing Travel Expenses of Employees in different categories
Employee_Records=[
    {"ID":1, "name":"Kohli","allocated_budget":5500,"transportation":2000, "accommodation":1500, "food":1000,"shopping":500,"activities":500},
    {"ID":2, "name":"Mirchi","allocated_budget":6000,"transportation":2500, "accommodation":2000, "food":1500,"shopping":1000,"activities":500},
    {"ID":3, "name":"Salaar","allocated_budget":7000,"transportation":3000, "accommodation":2500, "food":2000,"shopping":1500,"activities":1000},
    {"ID":4, "name":"Dhoni","allocated_budget":8000,"transportation":3500, "accommodation":3000, "food":2500,"shopping":2000,"activities":1500},
    {"ID":5, "name":"Rebel","allocated_budget":9000,"transportation":4000, "accommodation":3500, "food":3000,"shopping":2500,"activities":2000},
    {"ID":6, "name":"Jadeja","allocated_budget":10000,"transportation":4500, "accommodation":4000, "food":3500,"shopping":3000,"activities":2500},
    {"ID":7, "name":"Kalki","allocated_budget":11000,"transportation":5000, "accommodation":4500, "food":4000,"shopping":3500,"activities":3000},
    {"ID":8, "name":"Billa","allocated_budget":12000,"transportation":5500, "accommodation":5000, "food":4500,"shopping":4000,"activities":3500},
]

total_expenses=0
remaining_budget=0
highest_expenses=0
lowest_expenses=float('inf')
budget_utilization=0
remaining_percentage=0

highest_name=""
lowest_name=""

for i in Employee_Records:
    total=i["transportation"]+i["accommodation"]+i["food"]+i["shopping"]+i["activities"] 
    total_expenses+=total

    remaining=i["allocated_budget"]-total
    remaining_budget+=remaining

    remaining_percentage = (remaining / i["allocated_budget"]) * 100
    utilization=(total/i["allocated_budget"])*100

    print("\n-----------------------------")
    print("Employee ID:",i["ID"])
    print("Name:",i["name"])
    print("Total Expenses:",total)
    print("Remaning Budget:",remaining_budget)
    print("Remaining percentage:",round(remaining_percentage,2))
    print("Budget_Utilization:",round(utilization,2))

    if utilization>100:
        print("Budget Exceeded")
    elif utilization>80:
        print("High spending")
    elif utilization>50:
        print("Normal spending")
    else:
        print("Low spending")

    if total>highest_expenses:
        highest_expenses=total
        highest_name=i["name"]
        print("\nThe employee who spent the highest:",highest_name)

    if total<lowest_expenses:
        lowest_expenses=total
        lowest_name=i["name"]
        print("\nThe employee who spent the lowest:",lowest_name)

print("\nTotal Expenses of All Employees:", total_expenses)
print("Total Remaining Budget:", remaining_budget)

print("\nHighest Spending Employee:")
print("Name:", highest_name)
print("Expenses:", highest_expenses)

print("\nLowest Spending Employee:")
print("Name:", lowest_name)
print("Expenses:", lowest_expenses)

print("\nHighest and Lowest spenders:")
for i in Employee_Records:
    total_expenses=i["transportation"]+i["accommodation"]+i["food"]+i["shopping"]+i["activities"] 
    if total_expenses==highest_expenses:
        print("Highest spenders:",i["name"])
    if total_expenses==lowest_expenses:
        print("Lowest spenders:",i["name"])
    
required_percentage = float(input("Enter the remaining budget percentage limit: "))
print("\nEmployees with budget issues:")

for i in Employee_Records:
    total = i["transportation"] + i["accommodation"] + i["food"] + i["shopping"] + i["activities"]
    remaining = i["allocated_budget"] - total
    remaining_percentage = (remaining / i["allocated_budget"]) * 100

    if total > i["allocated_budget"]:
        print(i["name"], "- Budget Exceeded")
    elif remaining_percentage < required_percentage:
        print(i["name"], "- Less than", required_percentage,"% budget remaining")


print("\n---------- BUDGET UTILIZATION REPORT ---------")
total_group_expenses = 0

for i in Employee_Records:
    total = i["transportation"] + i["accommodation"] + i["food"] + i["shopping"] + i["activities"]
    total_group_expenses += total

average_expenses = total_group_expenses / len(Employee_Records)

print("Total Group Expenditure:", total_group_expenses)
print("Average Expenditure:", round(average_expenses, 2))

print("\n========== HIGHEST EXPENSE CATEGORY ==========")

transportation_total = 0
accommodation_total = 0
food_total = 0
shopping_total = 0
activities_total = 0

for i in Employee_Records:
    transportation_total += i["transportation"]
    accommodation_total += i["accommodation"]
    food_total += i["food"]
    shopping_total += i["shopping"]
    activities_total += i["activities"]

category_totals = {
    "Transportation": transportation_total,
    "Accommodation": accommodation_total,
    "Food": food_total,
    "Shopping": shopping_total,
    "Activities": activities_total
}

highest_category = max(category_totals, key=category_totals.get)

print("Highest Spending Category:", highest_category)
print("Total Spending:", category_totals[highest_category])

for i in Employee_Records:
    total_expenses = (
        i["transportation"] +
        i["accommodation"] +
        i["food"] +
        i["shopping"] +
        i["activities"]
    )

    allocated_budget = i["allocated_budget"]
    remaining_budget = allocated_budget - total_expenses
    budget_utilization = (total_expenses / allocated_budget) * 100

    if total_expenses > allocated_budget:
        spending_status = "Over Budget"
    else:
        spending_status = "Within Budget"

    print("Employee Name:", i["name"])
    print("Total Expenses:", total_expenses)
    print("Allocated Budget:", allocated_budget)
    print("Remaining Budget:", remaining_budget)
    print("Budget Utilization:", round(budget_utilization, 2), "%")
    print("Spending Status:", spending_status)
    print("-" * 40)
    
##reducing the budget dynamically
print("\n---------- DYNAMIC BUDGET REDUCTION ----------")
for i in Employee_Records:
    old_budget = i["allocated_budget"]
    reducing_budget = int(input("Enter reduced budget for " + i["name"] + ": "))

    if reducing_budget <= old_budget:
        new_budget = old_budget - reducing_budget
        i["allocated_budget"] = new_budget
        print("\nEmployee Name:", i["name"])
        print("Before Budget:", old_budget)
        print("Reduced Amount:", reducing_budget)
        print("After Reduced Budget:", new_budget)
    else:
        print("Reduction amount cannot exceed allocated budget.")
