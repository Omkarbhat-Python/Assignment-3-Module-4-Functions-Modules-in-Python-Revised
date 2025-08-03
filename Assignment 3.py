#Task 1: Calculate factorial Using function
# Define the factorial function using recursion
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)

# Call the function with a sample number
sample_number = int(input("Enter the number: "))
result = factorial(sample_number)

# Print the output
print(f"The factorial of {sample_number} is: {result}")



#task2: Using the Math module for calculations

import math

# Ask the user for a number
number = float(input("Enter a number: "))

# Perform calculations
sqrt_value = math.sqrt(number)
log_value = math.log(number)     # Natural logarithm
sine_value = math.sin(number)    # Sine in radians

# Display the results
print(f"Square root of {number}: {sqrt_value}")
print(f"Natural logarithm of {number}: {log_value}")
print(f"Sine of {number} (in radians): {sine_value}")