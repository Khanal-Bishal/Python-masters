# 1) Single quotes and double quotes
print('He said "Hi"')
print("I'm fine")

# 2) Backslashes and Windows file paths
print("C:\\new\\files")
print(r"C:\new\files")

# 3) Length of escape characters
print(len("\n"), len("\t"), len("\\"))

# 4) Raw strings and the backslash at the end
s1 = r"abc\ndef"
s2 = r"abc\\"
# s3 = r"abc\"   # This line causes an error
print(s1)
print(s2)