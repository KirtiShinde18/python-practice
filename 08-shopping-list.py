# =================================
# shopping list
# =================================

'''

    Given 
    ------
    Read Line By Line 
    1. print menu 
       - print("1. Add item)
       - print("2. View items)
       - print("3. Delete items)
       - print("4. Exist)
    2. Ask Your Choice
    3. if choice is 1 ask your product name and then add to list
    4. if choice is 2 display our list 
    5. if choice is 3 ask user for product number (index) and then delete from 
    6. if choice is 4 exist
    7. if choice is apart from 1-4 print invalid choice

    Feature 
    ------
    - Add item
    - View item
    - Delete item
    - Exist

'''


# ---------------
# Program 💻
# ---------------

items = []

# while True:
#     print("\n-------------- SHOPPING LIST MENU --------------")
#     print("1. Add item")
#     print("2. View items")
#     print("3. Delete item")
#     print("4. Exit")

#     choice = int(input("Enter your choice ──► "))

#     if choice == 1:
#         item = input("Enter product name ──► ")
#         items.append(item)
#         print("Item added successfully ✅")

#     elif choice == 2:
#         if len(items) == 0:
#             print("List is empty 🛒")
#         else:
#             print("Your Shopping List:")
#             for i in range(len(items)):
#                 print(i, "─►", items[i])

#     elif choice == 3:
#         if len(items) == 0:
#             print("Nothing to delete ❌")
#         else:
#             index = int(input("Enter index to delete ──► "))
#             if 0 <= index < len(items):
#                 removed = items.pop(index)
#                 print(f"Removed item: {removed} 🗑️")
#             else:
#                 print("Invalid index ❌")

#     elif choice == 4:
#         print("Exiting program... 👋")
#         break

#     else:
#         print("Invalid choice ❌ Please select 1-4")


products = []
while True:
    print("\n-------------- SHOPPING LIST MENU --------------")
    print("1. Add item")
    print("2. View items")
    print("3. Delete item")
    print("4. Exit")

    choice = int(input("Enter your choice ──► "))

    if choice == 1:
        name = input("Enter product name ──► ")
        products.append(name)
        print("Item added successfully ✅")

    elif choice == 2:
        print(products)
        print("Your Shopping List 🛒")

    elif choice == 3:
        index = int(input("Enter Product Number "))
        products.pop(index)
        print(f"Removed item: {products} 🗑️")

    elif choice == 4:
        break
    
    else :
        print("Invalid Choice ❌")
