#JOHN BRIAN DELA CRUZ
#BAET 2102
#SHOPPING LIST MANAGER

grocery_items = ["bananas", "cheese", "juice"]

grocery_items += ["carrots", "tuna"]
grocery_items = [item for item in grocery_items if item != "juice"]

print("Final shopping list:", grocery_items)
print("Number of items left:", len(grocery_items))
