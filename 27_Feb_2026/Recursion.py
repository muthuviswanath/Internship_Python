#Recursion:
# It is a programming technique where a function calls itself by breaking the given input
# into smaller inputs until the base case is reached

# Base Case - The condition that breaks the recursion (to prevent infinite calls)
# Recursion Case - Function that calls itself with smaller input
# Call Stack - Each recursive call is stored in the memory (stack area)

# Syntax:
# def recursive_function(input):
#       if base_case:
#                return result
#       else:
#               return recursive_function(smaller_input)

def print_natural_numbers(n):
    if n == 0:
        return 0
    return n + print_natural_numbers(n-1)
print(print_natural_numbers(5))