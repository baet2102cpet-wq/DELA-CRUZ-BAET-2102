#JOHN BRIAN DELA CRUZ
#BAET 2102
#GRADE LIST ANALYZER

quiz_results = []
counter = 1

while counter < 6:
    result = float(input(f"Enter quiz score {counter}: "))
    quiz_results += [result]
    counter += 1

print("Sorted scores:", sorted(quiz_results))
print("Highest score:", max(quiz_results))
print("Lowest score:", min(quiz_results))
print("Average score:", format(sum(quiz_results) / len(quiz_results), ".1f"))
