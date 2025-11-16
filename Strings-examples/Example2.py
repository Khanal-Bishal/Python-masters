# Simple demo of common string methods

text = "hello world! python is FUN."

print("Original string:", text)

# 1) Convert to all uppercase
print("upper() →", text.upper())

# 2) Convert to all lowercase
print("lower() →", text.lower())

# 3) Flip the case of each letter
print("swapcase() →", text.swapcase())

# 4) Title case (each word starts with an uppercase letter)
print("title() →", text.title())

# 5) Capitalize only the first letter of the whole string
print("capitalize() →", text.capitalize())

# 6) Check if a string is all uppercase
check_str = "HELLO"
print("String:", check_str, "→ isupper() =", check_str.isupper())
