def reverse_word(word):
    stack = []

    for char in word:
        stack.append(char)

    reversed_word = ""     #Empty string to store the reversed word

    while stack:       
        reversed_word += stack.pop()

    return reversed_word


word = input("Enter a word: ")

reversed_word = reverse_word(word)

if word == reversed_word:
    print("It is a palindrome")
else:
    print("Reversed word:", reversed_word)