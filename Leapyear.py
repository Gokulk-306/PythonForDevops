def leap_year(year):
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        return "The Given Year is Leap Year"
    else:
        return "The Given Year is Not Leap Year"

result = int(input("Enter a Year: "))
print(leap_year(result))