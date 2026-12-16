import random
import matplotlib.pyplot as plt

def optimal_ev(rolls_left):
    if rolls_left == 1:
        return 3.5
    cont = optimal_ev(rolls_left - 1)
    return sum(max(x, cont) for x in range(1, 7)) / 6

def simulate(rolls_left, n):
    total = 0
    for _ in range(n):
        left = rolls_left
        while True:
            x = random.randint(1, 6)
            left -= 1
            if left == 0 or x >= optimal_ev(left):
                total += x
                break
    return total / n

def simulate_fixed(rolls_left, n, threshold):
    total = 0
    for _ in range(n):
        left = rolls_left
        while True:
            x = random.randint(1, 6)
            left -= 1
            if left == 0 or x >= threshold:
                total += x
                break
    return total / n

rolls = int(input("How many rolls are allowed? "))
n = int(input("How many games do you wish to play? "))

print("Expected pay out per game: ", optimal_ev(rolls))
print("Average pay out per game: ", simulate(rolls, n))
print("Pay out when always keeping first roll: ", simulate_fixed(rolls, n, 1))

rolls_range = range(1, 7)
formula = [optimal_ev(r) for r in rolls_range]
simulated = [simulate(r, n) for r in rolls_range]
first_roll = [simulate_fixed(r, n, 1) for r in rolls_range]

plt.plot(rolls_range, formula, marker="o", label="Expected pay (optimal)")
plt.plot(rolls_range, simulated, marker="x", linestyle="--", label="Average pay (optimal)")
plt.plot(rolls_range, first_roll, marker="s", linestyle=":", label="Always keep first roll")
plt.xlabel("Rolls allowed")
plt.ylabel("Average payout")
plt.title("Optimal strategy vs always keeping the first roll")
plt.legend()
plt.grid(True)
plt.savefig("strategy_comparison.png", dpi=150)
plt.show()