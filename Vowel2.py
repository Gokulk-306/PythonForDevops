dic = {}
vowel = "aeiou"
str = input("Enter a string: ")
for i in vowel:
    dic[i] = 0
sum = 0
for i in str.lower():
    if i in vowel:
        sum += 1
print("The count  os vowels in the string :", sum)
for i in str.lower():
    if i in vowel:
        dic[i] += 1
print(dic)
