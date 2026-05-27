# =================================
# Age checker 
# =================================


'''

    Given 
    ------

    Read Line By Line 
    1. Ask the user for age.
    2. Convert age into an integer.
    3. Check if age is 18 or more .
    4. print the result .

'''


# ---------------
# Program 💻
# ---------------

age = int(input("Enter your age ──►  "))
if age < 18:
    print("You are not ❌ eligible (below 18).")
    
else:
    print("You are eligible (18+) ✅")
    