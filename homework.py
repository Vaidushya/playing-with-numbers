# LCM of two numbers
nl = int(input("Enter the larger number: "))
ns = int(input("Enter the smaller number: "))

# calculating LCM using euclidean algorithm
lcm = (nl * ns) // nl

# giving output to user
print(f"The LCM of the given number is {lcm}")