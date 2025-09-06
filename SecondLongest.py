word = input("Enter the string :").split()
word.sort(key=len, reverse=True)
first_word = word[0]
second_word = ""
for i in word:
    if len(i) < len(first_word):
        second_word = i
        break
if second_word:
    print("The second longest word :",second_word)
    print("The count of second longest word :",len(second_word))
else:
    print("There is no second longest word")
