equipment = [
    ("Laptop", 6, 9),
    ("Projector", 4, 6),
    ("Router", 2, 4),
    ("Printer", 3, 5),
    ("NAS", 5, 8)
]

budget = 10
n = len(equipment)

# Create DP table
dp = [[0 for _ in range(budget + 1)] for _ in range(n + 1)]

# Dynamic Programming calculation
for i in range(1, n + 1):
    name, cost, benefit = equipment[i - 1]

    for w in range(budget + 1):
        if cost <= w:
            dp[i][w] = max(
                dp[i - 1][w],
                benefit + dp[i - 1][w - cost]
            )
        else:
            dp[i][w] = dp[i - 1][w]

# Find selected equipment
selected = []
w = budget

for i in range(n, 0, -1):
    if dp[i][w] != dp[i - 1][w]:
        name, cost, benefit = equipment[i - 1]
        selected.append(name)
        w -= cost

selected.reverse()

# Display DP table
print("DYNAMIC PROGRAMMING TABLE")
print("Budget:", list(range(budget + 1)))

for i in range(n + 1):
    print(f"Item {i}:", dp[i])

# Display results
print("\n===== OPTIMAL EQUIPMENT SELECTION =====")
print("Selected equipment:", selected)
print("Total cost:", sum(
    item[1] for item in equipment if item[0] in selected
), "million rupiah")
print("Maximum benefit score:", dp[n][budget])
