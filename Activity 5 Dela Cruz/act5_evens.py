#JOHN BRIAN DELA CRUZ
#BAET 2102
#EVEN NUMBERS FILTER

values = [2, 11, 18, 25, 32, 37, 44, 49, 6, 15]

filtered_evens = list(filter(lambda item: item % 2 == 0, values))

print("Original list:", values)
print("Even numbers:", filtered_evens)
