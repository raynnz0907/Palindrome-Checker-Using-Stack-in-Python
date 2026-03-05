# Palindrome-Checker-Using-Stack-in-Python
A simple Python program that checks whether a word is a palindrome using the stack data structure. The program reverses the input word by pushing characters onto a stack and popping them to create the reversed word. It then compares the original word with the reversed version to determine if it is a palindrome.

# 🔁 Palindrome Checker Using Stack (Python)

A simple Python program that checks whether a word is a **palindrome** using a **stack data structure**.

A **palindrome** is a word that reads the same **forward and backward**.

Examples:

* `madam`
* `racecar`
* `level`

---

## 📌 Description

This program demonstrates how the **stack concept (LIFO – Last In, First Out)** can be used to reverse a word and check if it is a palindrome.

The program:

1. Takes a word as input from the user
2. Pushes each character into a stack (Python list)
3. Pops characters from the stack to reverse the word
4. Compares the reversed word with the original word

If both are the same → **Palindrome** ✅

---

## ⚙️ Features

✨ Uses **Stack Data Structure**
✨ Simple and beginner-friendly Python code
✨ Demonstrates **push and pop operations**
✨ Checks and prints if the word is a palindrome

---

## 🧠 Python Code

```python
def reverse_word(word):
    stack = []

    for char in word:
        stack.append(char)

    reversed_word = ""

    while stack:
        reversed_word += stack.pop()

    return reversed_word


word = input("Enter a word: ")

reversed_word = reverse_word(word)

if word == reversed_word:
    print("It is a palindrome")
else:
    print("Reversed word:", reversed_word)
```

---

## ▶️ Example Output

```
Enter a word: madam
It is a palindrome
```

```
Enter a word: hello
Reversed word: olleh
```

---

## 📚 Concepts Used

* Python Lists
* Stack Data Structure
* Functions
* Loops
* Conditional Statements

---

## 👨‍💻 Author

Created as a simple **Python learning project** to understand how **stacks work in palindrome checking**.

---

⭐ If you like this project, consider giving it a **star**!
