# =================================
# Even odd
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. Ask the user for number
    2. Check even or odd
    3. print the result .

    Logic 
    ------
    - If remainder is 0 , the nmber is even .
    - Otherwise , the number is odd.

'''

# ---------------
# Program 💻
# ---------------

num = int(input("Enter a number ──► "))
if num % 2 == 0:
    print("Even Number")
else:
    print("Odd number")