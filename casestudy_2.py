coins = [1000, 3000, 4000]
amount = 6000

# Create DP table
dp = [float('inf')] * (amount + 1)
dp[0] = 0

# Store selected coins
last_coin = [0] * (amount + 1)

# Dynamic Programming calculation
for x in range(1, amount + 1):
    for coin in coins:
        if coin <= x and dp[x - coin] + 1 < dp[x]:
            dp[x] = dp[x - coin] + 1
            last_coin[x] = coin

# Reconstruct coin combination
combination = []
x = amount

while x > 0:
    coin = last_coin[x]
    combination.append(coin)
    x -= coin

# Display DP table
print("DYNAMIC PROGRAMMING TABLE")

for x in range(amount + 1):
    if dp[x] != float('inf'):
        print(f"Rp{x}: {dp[x]} coins")
    else:
        print(f"Rp{x}: Not possible")

# Display results
print("\n===== MINIMUM COIN CHANGE =====")
print("Target amount: Rp", amount)
print("Minimum number of coins:", dp[amount])
print("Coin combination:", combination)
