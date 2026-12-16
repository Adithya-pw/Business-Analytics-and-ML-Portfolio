"""0-1 Knapsack solver using bottom-up Dynamic Programming.

Standard library only. Supports up to 30 items.

Usage
-----
    python knapsack_dp_solver.py          # interactive mode
    python knapsack_dp_solver.py --demo   # run the five validation scenarios
                                          # and cross-check them by brute force

Model
-----
    maximize    sum(profit[i] * x[i])
    subject to  sum(weight[i] * x[i]) <= capacity,   x[i] in {0, 1}

Recurrence (dp[i][w] = best profit using the first i items with capacity w)
---------------------------------------------------------------------------
    dp[0][w] = 0
    dp[i][w] = dp[i-1][w]                                          if weight[i] > w
    dp[i][w] = max(dp[i-1][w], profit[i] + dp[i-1][w - weight[i]]) otherwise

Time complexity O(n * C), space complexity O(n * C).
"""

from __future__ import annotations

import sys
from itertools import combinations
from typing import NamedTuple

MAX_ITEMS = 30


class KnapsackResult(NamedTuple):
    """Outcome of a knapsack solve."""

    optimal_profit: int
    selected_items: list[int]  # 1-based item numbers, ascending
    total_weight: int
    remaining_capacity: int


def validate_inputs(profit: list[int], weight: list[int], capacity: int) -> None:
    """Raise ValueError if the problem data are not a valid 0-1 knapsack instance."""
    n = len(profit)
    if not 1 <= n <= MAX_ITEMS:
        raise ValueError(f"Number of items must be between 1 and {MAX_ITEMS}, got {n}.")
    if len(weight) != n:
        raise ValueError(f"Expected {n} weights, got {len(weight)}.")
    if capacity < 0:
        raise ValueError("Capacity must be non-negative.")
    if any(p < 0 for p in profit) or any(w <= 0 for w in weight):
        raise ValueError("Profits must be >= 0 and weights must be > 0.")


def build_dp_table(profit: list[int], weight: list[int], capacity: int) -> list[list[int]]:
    """Build the (n + 1) x (capacity + 1) DP table.

    Row 0 and column 0 stay 0: no items, or no capacity, yields no profit.
    """
    n = len(profit)
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        item_profit, item_weight = profit[i - 1], weight[i - 1]
        for w in range(capacity + 1):
            dp[i][w] = dp[i - 1][w]                      # option 1: skip item i
            if item_weight <= w:                         # option 2: take item i
                take = item_profit + dp[i - 1][w - item_weight]
                if take > dp[i][w]:
                    dp[i][w] = take
    return dp


def recover_items(dp: list[list[int]], weight: list[int], capacity: int) -> list[int]:
    """Backtrack through the table to find which items were taken.

    If dp[i][w] differs from dp[i-1][w], item i must have been taken, so we
    record it and reduce the remaining capacity by its weight.
    """
    selected: list[int] = []
    w = capacity
    for i in range(len(weight), 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected.append(i)
            w -= weight[i - 1]
    selected.reverse()
    return selected


def solve_knapsack(profit: list[int], weight: list[int], capacity: int) -> KnapsackResult:
    """Solve a 0-1 knapsack instance and return profit, items and capacity usage."""
    validate_inputs(profit, weight, capacity)
    dp = build_dp_table(profit, weight, capacity)
    selected = recover_items(dp, weight, capacity)
    total_weight = sum(weight[i - 1] for i in selected)
    return KnapsackResult(dp[len(profit)][capacity], selected, total_weight, capacity - total_weight)


def brute_force_profit(profit: list[int], weight: list[int], capacity: int) -> int:
    """Exhaustive optimum, used only to cross-check the DP in --demo mode (n <= ~20)."""
    best = 0
    for r in range(len(profit) + 1):
        for subset in combinations(range(len(profit)), r):
            if sum(weight[i] for i in subset) <= capacity:
                best = max(best, sum(profit[i] for i in subset))
    return best


def print_result(result: KnapsackResult) -> None:
    """Print a solution in the report format."""
    print()
    print("Optimal Profit:", result.optimal_profit)
    print("Selected Items:")
    for item in result.selected_items:
        print("Item", item)
    print("Total Weight Used:", result.total_weight)
    print("Remaining Capacity:", result.remaining_capacity)


def run_interactive() -> None:
    """Read the problem from the console, solve it and print the result."""
    n = int(input("Enter number of items: "))
    while n < 1 or n > MAX_ITEMS:
        n = int(input(f"Items must be between 1 and {MAX_ITEMS}. Enter again: "))

    print("Enter profit of each item:")
    profit = list(map(int, input().split()))
    print("Enter weight of each item:")
    weight = list(map(int, input().split()))
    print("Enter knapsack capacity:")
    capacity = int(input())

    if len(profit) != n or len(weight) != n:
        sys.exit(f"Error: expected {n} profits and {n} weights.")
    try:
        print_result(solve_knapsack(profit, weight, capacity))
    except ValueError as err:
        sys.exit(f"Error: {err}")


# (profit, weight, capacity, expected optimal profit, expected items) from the five validation runs
DEMO_SCENARIOS = [
    ([60, 100, 120, 80, 90], [10, 20, 30, 15, 25], 50, 240, [1, 2, 4]),
    ([12, 30, 22, 45, 18, 40, 26, 35, 15], [3, 6, 5, 9, 4, 8, 6, 7, 3], 25, 125, [2, 4, 8, 9]),
    ([200, 150, 300, 120, 180, 250, 90, 210, 170, 130, 280, 100],
     [25, 18, 40, 15, 22, 35, 10, 28, 20, 16, 38, 12], 100, 830, [1, 2, 4, 7, 9, 12]),
    ([5, 9, 14, 7, 11, 20, 16, 8, 13, 6, 18, 10, 15, 4, 12],
     [2, 3, 5, 3, 4, 8, 6, 3, 5, 2, 7, 4, 6, 2, 5], 30, 82, [1, 2, 3, 5, 7, 8, 9, 10]),
    ([32, 47, 58, 21, 66, 39, 74, 28, 53, 81, 36, 62, 45, 70, 24, 57, 68, 41, 79, 33, 50, 64, 30, 72, 48],
     [5, 8, 11, 4, 13, 7, 15, 6, 10, 17, 6, 12, 9, 14, 5, 11, 13, 8, 16, 7, 10, 12, 6, 14, 9], 60, 334,
     [1, 2, 3, 4, 6, 9, 11, 25]),
]


def run_demo() -> None:
    """Run the validation scenarios, checking profit, feasibility and (n <= 15) brute force."""
    all_ok = True
    for k, (profit, weight, capacity, exp_profit, exp_items) in enumerate(DEMO_SCENARIOS, start=1):
        res = solve_knapsack(profit, weight, capacity)
        checks = {
            "profit matches report": res.optimal_profit == exp_profit,
            "items match report": res.selected_items == exp_items,
            "profit equals sum of chosen profits": res.optimal_profit == sum(profit[i - 1] for i in res.selected_items),
            "within capacity": res.total_weight <= capacity,
        }
        if len(profit) <= 15:
            checks["equals brute-force optimum"] = res.optimal_profit == brute_force_profit(profit, weight, capacity)
        ok = all(checks.values())
        all_ok &= ok
        print(f"Scenario {k} (n={len(profit)}, capacity={capacity}): profit={res.optimal_profit}, "
              f"weight={res.total_weight}, items={res.selected_items} -> {'PASS' if ok else 'FAIL'}")
        for name, passed in checks.items():
            if not passed:
                print(f"    failed check: {name}")
    print("\nAll scenarios passed." if all_ok else "\nSome scenarios FAILED.")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    if "--demo" in sys.argv[1:]:
        run_demo()
    else:
        run_interactive()
