# HCF of two numbers
nl = int(input("Enter the larger number: "))
ns = int(input("Enter the smaller number: "))

# calculating HCF using Euclidean algorithm
while(ns):
    nstore = ns
    ns = nl % ns
    nl = nstore


# giving output to user
print(f"The HCF of the given number is {nl}")
