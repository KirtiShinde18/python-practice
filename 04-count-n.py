# =================================
# count n
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. print number from 1 to 10
    2. Ask your to input a limit
    3. print number fom 1 to limit

    Logic 
    ------
    - range (1, 11) starts at 1 and stops before 11 so it prints 1 to 10.

'''

# ---------------
# Program 💻
# ---------------

for item in range(1, 11):
    print(item)

print("\n----------------- 2nd Task -----------------")
limit = int(input("Enter a limit ──►  "))
for item in range(1, limit + 1):
    print(item)