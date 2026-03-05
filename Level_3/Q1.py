with open("doc.txt", "w") as file:
    file.write("Hello I am a file")

with open("doc.txt", "r") as file:
    content = file.read()

all_words = content.split()

even_words = []
for word in all_words:
    if len(word) % 2 == 0:
        even_words.append(word)

print("All words:", all_words)
print("Even length words:", even_words)