input_sentence = "Hello, World! Welcome to Python programming"

word_list = input_sentence.split()

word_list.reverse()

reversed_sentence = " ".join(word_list)

print("original sentence:", input_sentence)
print("reversed sentence:", reversed_sentence)