import sys

def Array_sum(arr):
    sum =0
    for i in range (len(arr)):
        sum += arr[i]
    return sum
if __name__ == "__main__":
    args=sys.argv[1:]
    num = []
    for i in args:
        num.append(int(i))
    print("Sum of Arrays",Array_sum(num))
