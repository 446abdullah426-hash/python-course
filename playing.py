# activity 1
number = int(input("enter a number: "))
original = number 
reverse = 0 
while number > 0: 
    last_digit = number % 10 
    reverse = reverse * 10 + last_digit
    number = number // 10 
if original == reverse:
    print(original, "is  a palindrome number.")
else:
     print(original, "is not a palindrome number.")





 # activity 2 

 num1 = int(input("enter a number "))
 num2 = int(input("eneter another number"))
 smaller = min(num1, num2)
 hcf = 1 
 for i in range(1, smaller + 1):
    if num1 % i == 0 and num2 % i == 0:
        hcf = i 

print("Hcf:", hcf)
