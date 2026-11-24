# Binary Search
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
target = 70
low = 0
high = len(numbers) - 1
checks = 0

while low <= high:
    mid = (low + high) // 2
    checks += 1
    if numbers[mid] == target:
        print("Element found at index:", mid)
        break
    elif numbers[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print("Total checks:", checks)

# Recursions
def countdown(n):
    global calls
    calls += 1
    if n == 0:
        print(0)
        return
    print(n)
    countdown(n - 1)

calls = 0
countdown(5)
print("Total function calls:", calls)

n = 8

# Halving Loop O(log n)
value = n
halving_steps = 0
while value > 0:
    halving_steps += 1
    value = value // 2
print("Halving loop:", halving_steps)

# Single loop = O(n)
single_steps = 0
for i in range(n):
    single_steps += 1
print("Single loop steps:", single_steps)

# Nested loop O(n^2)
nested_steps = 0
for i in range(n):
    for j in range(n):
        nested_steps += 1
print("Nested loop steps:", nested_steps)