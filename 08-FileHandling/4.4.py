file_name = 'it_company.csv'

with open(file_name, 'r') as file:
    lines = file.readlines()

for start in range(0, len(lines), 5):
    for line in lines[start:start + 5]:
        print(line, end='')

    if start + 5 < len(lines):
        print('Press Enter key...')
        input()