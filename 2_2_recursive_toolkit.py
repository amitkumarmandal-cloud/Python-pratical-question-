# Name: Amit Kumar Mandal
# ERP/Roll No: 10169
# Unit: 2 | Question: 2.2
# Functional Data Pipeline & Recursive Toolkit

operation_count = 0

def fibonacci(n):
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

def factorial(n):
    if n <= 1:
        return 1
    return n * factorial(n - 1)

def recursive_sum(values):
    if not values:
        return 0
    return values[0] + recursive_sum(values[1:])

def binary_search(values, target, low=0, high=None):
    if high is None:
        high = len(values) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if values[mid] == target:
        return mid
    if target < values[mid]:
        return binary_search(values, target, low, mid - 1)
    return binary_search(values, target, mid + 1, high)

def greet(message="Welcome", name="Student"):
    global operation_count
    operation_count += 1
    print(message + ",", name)

def add_numbers(a, b=0):
    global operation_count
    operation_count += 1
    return a + b

def transform_data(numbers, discount=10):
    clean = list(filter(lambda x: x >= 0, numbers))
    evens = list(filter(lambda x: x % 2 == 0, clean))
    discounted = list(map(lambda x: round(x * (1 - discount / 100), 2), evens))
    squared = list(map(lambda x: x ** 2, evens))
    return clean, evens, discounted, squared

print("1. Fibonacci sequence")
count = int(input("How many terms? "))
print([fibonacci(i) for i in range(max(0, count))])

print("\n2. Factorial")
number = int(input("Enter a non-negative integer: "))
if number < 0:
    print("Factorial is not defined for negative numbers.")
else:
    print("Factorial:", factorial(number))

print("\n3. Recursive list sum and binary search")
values = sorted(int(x) for x in input("Enter integers separated by spaces: ").split())
print("Sorted list:", values)
print("Recursive sum:", recursive_sum(values))
target = int(input("Enter value to search: "))
print("Index:", binary_search(values, target))

print("\n4. Default arguments, keyword arguments and scope")
greet(name="Amit")
print("Addition:", add_numbers(12, b=8))
print("Operations executed:", operation_count)

print("\n5. Lambda, filter and map pipeline")
numbers = [int(x) for x in input("Enter numbers (space separated): ").split()]
clean, evens, discounted, squared = transform_data(numbers)
print("Clean non-negative values:", clean)
print("Even values:", evens)
print("After 10% discount:", discounted)
print("Squared even values:", squared)
