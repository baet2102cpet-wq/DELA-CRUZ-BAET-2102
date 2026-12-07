#JOHN BRIAN DELA CRUZ
#BAET 2102
#SKIP THE THREES

current = 1
total = 0

while current <= 50:
    if current % 3 != 0:
        print(current, end=" ")
        total += current
    current += 1

print()
print("Sum:", total)
