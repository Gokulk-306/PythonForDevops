a = "I am a Development Operation Engineer"
str = a.lower()
count = 0
vowels = "aeiou"
for i in str:
    if i in vowels:
        count += 1
print("The count of vowels :",count)