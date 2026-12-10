# file = open("sample.txt", "r")
# content = file.read()
# print(content)
# file.close()

# with open("sample.txt", "r") as file:
#     content = file.read()
#     print(content)

# with open("sample.txt", "r") as file:
#     for line in file:
#         print(line.strip())

# with open("output.txt", "w") as file:
#     file.write("Hello, Python!\n")
#     file.write("Learning file handling.")


# with open("output.txt", "a") as file:
#     file.write("\nThis line was added later.")


# with open("sample.txt", "r", encoding="utf-8") as file:
#     content = file.read()


# with open('output.txt','r', encoding = 'utf-8') as file:
#     print(file.read())

# with open('output.txt','r', encoding = 'utf-8') as file:
#     for line in file:
#         print(line.strip())

# with open('output.txt','a',encoding='utf-8') as file:
#     file.write("\nThis line was added later.")  
         
with open('output.txt','r', encoding = 'utf-8') as file:
    print(file.read())


try:
    with open('missing.txt','r',encoding='utf-8') as file:
        content = file.read()
        print(content)

except FileNotFoundError:
    print("The file does not exist!")
