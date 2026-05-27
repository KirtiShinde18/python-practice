# =================================
# Sum
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. Ask your to input a limit
    2. print sum of numbers 

    Logic 
    ------
    - If User enter : 5
    - total = 1 + 2 + 3 + 4 + 5

'''


# ---------------
# Program 💻
# ---------------

limit = int(input("Enter a number ──► "))

sum = 0

for item in range(1, limit + 1):
    sum = sum + item
print("Sum is : " , sum)