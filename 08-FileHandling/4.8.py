with open('files.txt', 'r') as file:
    for line in file:
        file_name = line.strip()
        if '.' in file_name and len(file_name.rsplit('.', 1)[1]) == 4:
            print(file_name)