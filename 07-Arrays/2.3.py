# Weekly expenses for different categories
# [Food, Transport, Utilities]
monthly_expenses = [
   [200, 50, 100],  # Week 1
   [180, 60, 110],  # Week 2
   [220, 55, 105],  # Week 3
   [210, 65, 95]    # Week 4
]
food=0
transport=0
utilities=0
weeks=[]
# Calculates expenses
# Use loop statements
for week in monthly_expenses:
    food+= week[0]
    transport= week[1]
    utilities= week[2]

total = food+transport+utilities

week1= monthly_expenses[0][0] + monthly_expenses[0][1] + monthly_expenses[0][2]
week2 = monthly_expenses[1][0] + monthly_expenses[1][1] + monthly_expenses[1][2]
week3 = monthly_expenses[2][0] + monthly_expenses[2][1] + monthly_expenses[2][2]
week4 = monthly_expenses[3][0] + monthly_expenses[3][1] + monthly_expenses[3][2]
...
...

# Print expenses
print('MONTHLY EXPENSES')
print('----------------')
print('Food:',food)
print('Transport:',transport)
print('Utilities:',utilities)
print('Week 1:', week1)
print('Week 2:',week2)
print('Week 3:',week3)
print('Week 4:',week4)
print('---------------')
print('TOTAL:',total)