str = input("Enter the string :").split()
max_word =""
max_count =0
for i in range (0,len(str)):
    if len(str[i])>max_count:
        max_count = len(str[i])
        max_word = str[i]
print("The longest word :",max_word)
print("The count of longest word :",max_count)