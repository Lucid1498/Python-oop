# Design a recursive function to calculate the harmonic sum of n(n is from user, n<500).
# Note: The harmonic sum is the sum of reciprocals of the positive integers. 
# Example: 1+1/2+1/3+1/4+1/5+…1/n.

# harmonicSum.py

def harmonic_sum(n):
    if n < 1:
        return 0
    elif n == 1:
        return 1
    else:
        return 1 / n + harmonic_sum(n - 1)

# Input from user
try:
    n = int(input("Enter a positive integer less than 500: "))
    if n < 500:
        print("Harmonic sum:", harmonic_sum(n))
    else:
        print("Please enter a number less than 500.")
except ValueError:
    print("Invalid input! Please enter a positive integer.")
