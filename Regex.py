import re

text = "The lazy brown fox"
pattern = r"brown"
replacement = "red"

replace = re.sub(pattern, replacement, text)
print(replace)
