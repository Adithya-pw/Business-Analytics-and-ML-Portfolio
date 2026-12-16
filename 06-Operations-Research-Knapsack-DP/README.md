# 06 · 0-1 Knapsack Solver with Dynamic Programming

A dependency-free Python solver (standard library only) for the 0-1 Knapsack Problem, built for *DA2431 Introduction to Operations Research* (University of Moratuwa).

**Script:** [`knapsack_dp_solver.py`](knapsack_dp_solver.py) · supports 1–30 items

## Formulation

Given `n` items with profit `p[i]`, weight `w[i]` and capacity `C`:

```
maximize    Σ p[i]·x[i]
subject to  Σ w[i]·x[i] ≤ C,    x[i] ∈ {0, 1}
```

## Dynamic programming recurrence

Let `dp[i][w]` be the best profit using only the first `i` items with capacity `w`.

```
dp[0][w] = 0                                                     (no items)
dp[i][0] = 0                                                     (no capacity)
dp[i][w] = dp[i-1][w]                                            if w[i] > w
dp[i][w] = max( dp[i-1][w],  p[i] + dp[i-1][w - w[i]] )          otherwise
```

The optimal profit is `dp[n][C]`.

## Recovering the chosen items (backtracking)

Start at `(n, C)` and walk the rows upward. If `dp[i][w] ≠ dp[i-1][w]`, item `i` was taken: record it and set `w ← w − w[i]`. Otherwise item `i` was skipped. Reverse the list at the end to report items in ascending order.

## Complexity

| | |
|---|---|
| Time | O(n · C) |
| Space | O(n · C) (the full table is kept for backtracking; O(C) is possible if only the profit is needed) |

The method is *pseudo-polynomial*: it is efficient when `C` is moderate, but grows with the numeric value of the capacity.

## Usage

```bash
python knapsack_dp_solver.py          # interactive: items, profits, weights, capacity
python knapsack_dp_solver.py --demo   # runs the five validation scenarios below
```

```
Enter number of items: 5
Enter profit of each item:
60 100 120 80 90
Enter weight of each item:
10 20 30 15 25
Enter knapsack capacity:
50

Optimal Profit: 240
Selected Items:
Item 1
Item 2
Item 4
Total Weight Used: 45
Remaining Capacity: 5
```

`solve_knapsack(profit, weight, capacity)` can also be imported and returns a `KnapsackResult` with `optimal_profit`, `selected_items`, `total_weight` and `remaining_capacity`.

## Validation

`--demo` runs five scenarios of increasing size and checks that the profit equals the sum of the selected items' profits, that the weight stays within capacity, and (for n ≤ 15) that the result equals an exhaustive brute-force optimum.

| n | Capacity | Optimal profit | Selected items | Weight used |
|---|---|---|---|---|
| 5 | 50 | 240 | 1, 2, 4 | 45 |
| 9 | 25 | 125 | 2, 4, 8, 9 | 25 |
| 12 | 100 | 830 | 1, 2, 4, 7, 9, 12 | 100 |
| 15 | 30 | 82 | 1, 2, 3, 5, 7, 8, 9, 10 | 30 |
| 25 | 60 | 334 | 1, 2, 3, 4, 6, 9, 11, 25 | 60 |

When several selections tie for the optimal profit, the solver reports one of them; all are optimal.
