# Exercise 1: Character Counter
text = input("Enter a string of text: ")
print(text)
print(len(text))

# Exercise 2: Name & Initials
first_name = input("Enter your first name: ")
last_name = input("Enter your last name: ")
print(f"{first_name} {last_name}")
print(f"{first_name[0].upper()}.{last_name[0].upper()}.")

# Exercise 3: Text Inspector
text = input("Enter a string: ")
print("Ends with period:", text.endswith("."))
print("All alphabetic:", text.isalpha())
print("Contains 'x':", "x" in text)
print("Modified text:", text.replace("e", "E"))

# Exercise 4: First & Last Character Stats
sentence = input("Enter a sentence: ")
first_char = sentence[0]
last_char = sentence[-1]
print(f"First character '{first_char}' appears {sentence.count(first_char)} times.")
print(f"Last character '{last_char}' appears {sentence.count(last_char)} times.")
