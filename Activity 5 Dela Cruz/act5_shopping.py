#JOHN BRIAN DELA CRUZ
#BAET 2102
#SHOPPING LIST MANAGER

grocery_items = ["rice", "eggs", "milk"]

grocery_items += ["bread", "apples"]
grocery_items = [product for product in grocery_items if product != "milk"]

print("Final shopping list:", grocery_items)
print("Number of items left:", grocery_items.__len__())
