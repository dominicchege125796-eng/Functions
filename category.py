# input method
def inputs():
    num1 = int(input("First number: "))
    num2 = int(input("Second number: "))
    num3 = int(input("Third number: "))
    num4 = int(input("Fourth number: "))
    return num1, num2, num3, num4


# calculation function
def calculate(a, b, c, d):
    total = a + b + c + d
    average = total / 4
    return total, average


# find max and min
def category(w, x, y, z):
    arr = [w, x, y, z]
    large = max(arr)
    low = min(arr)
    return large, low


# output function
def show(sums, avrg, maxi, mini):
    print(f"Sum: {sums}")
    print(f"Average: {avrg}")
    print(f"Maximum: {maxi}")
    print(f"Minimum: {mini}")


# main
num1, num2, num3, num4 = inputs()
total, avg = calculate(num1, num2, num3, num4)
maximum, minimum = category(num1, num2, num3, num4)
show(total, avg, maximum, minimum)