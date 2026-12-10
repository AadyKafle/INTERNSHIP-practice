def vowelcounter(strring : str) -> int:
    vowel_count : int = 0
    vowels : str = 'aeiouAEIOU'
    for char in strring:
        if char in vowels:
            vowel_count += 1
    return vowel_count



text = input("Enter a string: ")
result = vowelcounter(text)
print("Number of vowels in the string:", result)