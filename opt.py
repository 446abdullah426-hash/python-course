
# 1 
number = int(input("Enter a number: "))

if number <= 1:
    print(number, "is not a prime number.")
else:
    isPrime = True

    for i in range(2, int(number ** 0.5) + 1):
        if number % i == 0:
            isPrime = False
            break

    if isPrime:
        print(number, "is a prime number.")
    else:
        print(number, "is not a prime number.")


       
       
       
       
# activity 2 

n = int(input("Enter the limit: "))
isPrime = [True] * (n + 1)

if n >= 0:
    isPrime[0] = False

if n >= 1:
    isPrime[1] = False

for i in range(2, int(n ** 0.5) + 1):
    if isPrime[i]:
        for j in range(i * i, n + 1, i):
            isPrime[j] = False

print("Prime Numbers up to", n, "are:")

for i in range(2, n + 1):
    if isPrime[i]:
        print(i, end=" ")
