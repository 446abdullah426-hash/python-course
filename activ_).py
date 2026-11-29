# Armstrong Number

number = int(input("Enter a number: "))
original = number
digits = len(str(number))
total = 0

while number > 0:
    digit = number % 10
    power = digit ** digits
    total = total + power
    number = number // 10

if total == original:
    print(original, "is an Armstrong Number")
else:
    print(original, "is not an Armstrong Number")


# Factors

n = int(input("Enter a number: "))
i = 1

while i * i <= n:
    if n % i == 0:
        print(i)
        pair = n // i
        if pair != i:
            print(pair)
    i = i + 1

    
# roman numeral 

roman = {
    "I" = 1,
    "V" = 5, 
    "X" = 10, 
    "L" = 50, 
    "C" = 100, 
    "D" = 500, 
    "M" = 1000 
}
s = input("enter a roman numeral: ").upper()
total = 0 
for i in range(len(s)):
    current = roman[s[i]]
    if i + 1 < len(s):
        next_value = roman[s[i + 1]]
        if current < next_value:
            total = total - current
        else:
            total = total + current 
    else:
       total = total + current 
print("integer value:", total)

