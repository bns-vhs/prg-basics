def read_from_file(name):
    with open(name, 'r') as file:
        return file.read()


file_content = read_from_file('pets.txt')
print(file_content)

word_count = len(file_content.split())
print('Number of words:', word_count)