import re


text = input('Enter text: ')
vowels = re.findall(r'[aeiou]', text, re.IGNORECASE)

print('Number of vowels:', len(vowels))