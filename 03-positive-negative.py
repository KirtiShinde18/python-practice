# =================================
# Positive - Negative  Zero
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. Ask the user for number
    2. Check if number is positive or negative
    3. print the result .

    Logic 
    ------
    - Greater than 0 means positive .
    -less than 0 means negative
    - Otherwise it is zero.

'''

# ---------------
# Program 💻
# ---------------

num = int(input("Enter a number ──► "))
if num > 0 :
    print("Positive")
elif num < 0:
    print("Negative")
else:
    print ("Zero")