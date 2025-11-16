samples = [
    "Hello",          # letters only
    "中文",            # Chinese letters (still counts as alphabetic)
    "Hello123",       # letters + digits
    "12345",          # decimal digits
    "٢٣٤",            # Arabic-Indic digits (decimal)
    "²",              # superscript 2 (digit but not decimal)
    "Ⅳ",              # Roman numeral IV (numeric but not digit/decimal)
    "  \t\n",         # spaces, tab, newline
    "",               # empty string
    "Hello World",    # title style
    "hello world",    # all lowercase
    "Hello world",    # first word capitalized
]

def show_checks(s: str):
    print(f"String: {repr(s)}")
    print("  isalpha  :", s.isalpha())
    print("  isalnum  :", s.isalnum())
    print("  isdecimal:", s.isdecimal())
    print("  isdigit  :", s.isdigit())
    print("  isnumeric:", s.isnumeric())
    print("  isspace  :", s.isspace())
    print("  istitle  :", s.istitle())
    print()

for s in samples:
    show_checks(s)
