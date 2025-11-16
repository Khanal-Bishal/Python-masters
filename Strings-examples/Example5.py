# Demo of find() and index()
text = "I love learning Python programming."

# find() - returns index if found, -1 if not
print(len(text))
pos1 = text.find("Python")
pos2 = text.find("Java")

print("find('Python') →", pos1)
print("find('Java') →", pos2)

# index() - returns index if found, raises ValueError if not
pos3 = text.index("Python")
print("index('Python') →", pos3)

try:
    pos4 = text.index("Java")
    print("index('Java') →", pos4)
except ValueError:
    print("index('Java') → Error: substring not found")
