# takeing input from user 
num = int(input("Enter a number to check if is palindrome or not: "))
reverse = 0

# reversing the number
while num > 0:
    digit = num % 10
    reverse = reverse * 10 + digit
    num //= 10

#giving output to user
if num == reverse:
    print("The number is palindrome")

else: 
    print("The number is not palindrome")

