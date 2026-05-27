# =================================
# odd-even limit
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. Ask your to input a limit
    2. print only even numbers 

    Logic 
    ------
    - check every number from 1 to 20
    - print only if the number is even

'''


# ---------------
# Program 💻
# ---------------

limit = int(input("Enter Limit ──► "))

for item in range(1, limit + 1):
    if item % 2 == 0:
        print(item)