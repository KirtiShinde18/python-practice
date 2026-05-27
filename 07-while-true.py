# =================================
# While true
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. print menu with two option 1 say hello and 2 exist
    2. if user enters 1 print hello
    3. if user enters 2 exist program
    4. user enter any number apart from1 and 2 say invalid choice

    Hint 
    ------
    - while True means keep running while we use break

'''


# ---------------
# Program 💻
# ---------------

while True:
    print("\n ---------------- Menu --------------")
    print("1. Say hello")
    print("2. Exit")

    choice = int(input("Enter Your Option ──► "))

    if choice == 1:
        print("Hello 👋🏻")

    elif choice == 2:
        print("Existing Program... Thank you 🌸")
        break 

    else:
        print("Invalid Choice ❌ Please enter 1 or 2 ")

