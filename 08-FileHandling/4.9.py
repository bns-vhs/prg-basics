import csv


print('GRAPHIC DESIGNERS')
print('=================')

with open('it_company.csv', 'r', newline='') as file:
    employees = csv.DictReader(file)
    for employee in employees:
        if employee['Job Title'] == 'Graphic Designer':
            print(
                f"{employee['First Name']} {employee['Last Name']},"
                f"{employee['Email']}"
            )