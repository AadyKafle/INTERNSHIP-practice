name = "Aaditya Kafle"

print(name.upper())       # AADITYA KAFLE
print(name.lower())       # aaditya kafle
print(name.capitalize())  # Aaditya kafle
print(name.title())       # Aaditya Kafle
print(name.swapcase())    # aADITYA kAFLE





text = "   Hello Python   "

print(text.strip())
print(text.lstrip())
print(text.rstrip())




text = "I love Java"

new_text = text.replace("Java", "Python")

print(new_text)




#split converts string into a list of substrings based on a specified delimiter (default is whitespace)

text = "Python,Java,JavaScript"

languages = text.split(",")

print(languages)

['Python', 'Java', 'JavaScript']


sentence = "I am learning Python"

words = sentence.split()

print(words)







languages = ["Python", "Java", "JavaScript"]

result = ", ".join(languages)

print(result)




#boolean

text = "Python123"

print(text.startswith("Python"))  # True
print(text.endswith("123"))       # True
print(text.isalpha())             # False
print(text.isdigit())             # False
print(text.isalnum())             # True



text = "Python is easy. Python is powerful."

print(text.count("Python"))  # 2
print(text.find("easy"))     # 10
print(text.find("Java"))     # -1



name = "Aaditya"

# name[0] = "a"  # TypeError
name = "a" + name[1:]
print(name)


sentence = "Python is useful for automation"

new_list =sentence.split()

languages = ["Python", "JavaScript", "Java", "SQL"]
combined_string = " ".join(languages)


new_text = "Python Programming"
vowels = "aeiouAEIOU"
total_vowels = sum(1 for char in new_text if char in vowels)
print(f"Total number of vowels in the string: {total_vowels}")
count_a = 0
count_e = 0
count_i = 0
count_o = 0
count_u = 0
# for char in new_text:
#     if 'a'|'A' in char:
#         count_a += 1
#     elif 'e'|'E' in char:
#         count_e += 1
#     elif 'i'|'I' in char:
#         count_i += 1
#     elif 'o'|'O' in char:
#         count_o += 1
#     elif 'u'|'U' in char:
#         count_u += 1


for char in new_text:
    if char.lower() == 'a':
        count_a += 1
    elif char.lower() == 'e':
        count_e += 1
    elif char.lower() == 'i':
        count_i += 1
    elif char.lower() == 'o':
        count_o += 1
    elif char.lower() == 'u':
        count_u += 1

print(f"Number of 'a' in the string: {count_a}")
print(f"Number of 'e' in the string: {count_e}")
print(f"Number of 'i' in the string: {count_i}")
print(f"Number of 'o' in the string: {count_o}")
print(f"Number of 'u' in the string: {count_u}")



user_input = input("Enter a number: ")

if user_input.isdigit():
    print("Valid: contains only digits")
else:
    print("Invalid: contains something other than digits")
