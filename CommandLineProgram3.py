import sys


def EvenArray(arr):
    arr2 = []
    for i in range (0,len(arr)):
        if arr[i] % 2 == 0:
            arr2.append(arr[i])
    return arr2

if __name__ == "__main__":
    a = sys.argv[1:]
    num = []
    for i in a:
        num.append(int(i))
    print("Even_Array:",EvenArray(num))
