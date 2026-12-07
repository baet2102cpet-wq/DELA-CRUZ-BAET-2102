#JOHN BRIAN DELA CRUZ
#BAET 2102
#NAME REVERSER

collected_names = []

for position in range(1, 6):
    entry = input(f"Enter name {position}: ")
    collected_names.append(entry)

reverse_names = collected_names.copy()
reverse_names.reverse()
sorted_names = sorted(collected_names, key=str.lower)

print("Names in reverse order:", reverse_names)
print("Names in alphabetical order:", sorted_names)
print("Original list (unchanged):", collected_names)
