#JOHN BRIAN DELA CRUZ
#BAET 2102
#EVEN NUMBERS FILTER

values = [12, 7, 9, 4, 15, 22, 31, 18, 6, 11]

filtered_evens = list(filter(lambda item: item % 2 == 0, values))

print("Original list:", values)
print("Even numbers:", filtered_evens)
