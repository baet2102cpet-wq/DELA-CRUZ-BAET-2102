#JOHN BRIAN DELA CRUZ
#BAET 2102
#MULTIPLICATION GRID

while True:
    try:
        grid_size = int(input("Size: "))
        if grid_size in range(1, 11):
            break
        print("Please enter a size from 1 to 10.")
    except ValueError:
        print("Invalid input. Please enter an integer from 1 to 10.")

for row_number in range(1, grid_size + 1):
    products = []
    for factor in range(1, grid_size + 1):
        products.append(f"{row_number * factor:4d}")
    print("".join(products))
