from collections import Counter
import string

with open('sample.txt', 'r', encoding='utf-8') as file:
    content = file.read()
    content = content.lower()
    translation = str.maketrans("", "", string.punctuation)
    content = content.translate(translation)
    
    # content = content.translate(str.maketrans("", "", string.punctuation))



# .lower() converts everything to lowercase.
# string.punctuation contains punctuation characters such as .,!?.
# str.maketrans() creates a translation table. maketrans("replace the char","with this","delete this")")
# .translate() removes those punctuation characters.

words = content.split()
word_count = Counter(words)
print('unique words ',len(word_count))  # unrepeated
print('total number of words', len(words))  # repeated
print("Top 10 most common words:")

for word,count in word_count.most_common(10):
    print(word, ":", count)