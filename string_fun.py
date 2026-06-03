# Create a script string_fun.py that:

# Prompts the user for a word.
# Prints the length of the word.
# Prints the word in all uppercase.
# Prints the word repeated 3 times (on the same line or separate lines).
# This task will help practice string operations and is optional for additional practice.

result = input("Enter a word: ")
print("The length of the word is:", len(result))
print("The word in uppercase is:", result.upper())
print("The word repeated 3 times is:", result * 3)
print("Or, alternately:" + ("\n" + result) * 3)
