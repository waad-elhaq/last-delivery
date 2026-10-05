# Knapsack Complexity Documentation

This file implements a 0/1 knapsack solver with memoization and item reconstruction.

The code is in [knapsack.py](./knapsack.py).

## 1. Overall idea

The algorithm solves the classic optimization problem:

- We have `n` commands (items)
- Each command has:
  - `volume`
  - `priority`
- We must maximize total priority without exceeding `capacity`

Because each command can either be taken or skipped, this is a 0/1 knapsack problem.

The main optimization is memoization:

- A state is represented by `(cmd, remaining_capacity)`
- The result of each state is stored once in `memo`
- Later calls reuse the stored value instead of recomputing it

## 2. Part-by-part complexity

Assume:

- `n = len(commandes)`
- `C = capacity`

### Part A: `n = len(commandes)`

```python
n = len(commandes)
```

- Time complexity: `O(1)`
- Space complexity: `O(1)`

This is just a length lookup.

### Part B: `memo = {}` and recursive subproblem definition

```python
def solve(cmd, remaining_capacity):
    ...
    key = (cmd, remaining_capacity)
    if key in memo:
        return memo[key]
```

The key insight is that the problem depends only on:

- how many commands are still available (`cmd`)
- how much capacity remains (`remaining_capacity`)

So the number of distinct states is bounded by:

- `cmd` values: `0..n`
- `remaining_capacity` values: `0..C`

This gives at most:

- `(n + 1) * (C + 1)` states

Thus:

- Time to create and consult memo entries: `O(1)` per state
- Total time for the memoized DP: `O(n * C)`
- Space used by `memo`: `O(n * C)`

There is also recursion depth up to `n`, so the recursion stack adds:

- `O(n)` auxiliary stack space

### Part C: Base cases in `solve`

```python
if cmd == 0 or remaining_capacity == 0:
    return 0
```

This runs in constant time for each state.

- Time: `O(1)` per call
- Since each state is visited once in memoized DP, this cost is included in the total `O(n * C)`

### Part D: Skip/take decision for one command

```python
commande = commandes[cmd - 1]

if commande.volume > remaining_capacity:
    result = solve(cmd - 1, remaining_capacity)

else:
    skip = solve(cmd - 1, remaining_capacity)
    take = commande.priority + solve(cmd - 1, remaining_capacity - commande.volume)
    result = max(skip, take)
```

For a valid state:

- It performs a constant number of arithmetic and comparison operations
- It makes at most 2 recursive calls
- Each recursive call is resolved through memoization and thus not recomputed unnecessarily

So the complexity of this branch remains dominated by the number of states, not by the branching itself.

- Time per state: `O(1)`
- Total DP time: `O(n * C)`
- Space: `O(n * C)` for memo table

### Part E: Reconstructing selected commands

```python
selected_commandes = []
remaining_capacity = capacity

for i in range(n, 0, -1):
    commande = commandes[i - 1]

    if commande.volume <= remaining_capacity:
        skip = solve(i - 1, remaining_capacity)
        take = commande.priority + solve(i - 1, remaining_capacity - commande.volume)

        if take > skip:
            selected_commandes.append(commande)
            remaining_capacity -= commande.volume
```

This loop iterates once over all items:

- Number of iterations: `n`
- Each iteration does a constant amount of work

Therefore:

- Time complexity: `O(n)`
- Extra space: `O(k)` for the selected list, where `k <= n`

The reconstruction step is not the bottleneck; the memoized DP is the expensive part.

### Part F: Final totals

```python
total_volume = capacity - remaining_capacity

total_priority = sum(commande.priority for commande in selected_commandes)
```

- `total_volume` is computed in `O(1)` time
- `total_priority` sums over the selected commands, so it is `O(k)`, with `k <= n`

Thus:

- Time: `O(n)` in the worst case
- Space: `O(k)` for the selected item list

## 3. Total complexity

Combining all parts, the dominant cost is the DP table.

### Time complexity

- DP computation: `O(n * C)`
- Reconstruction loop: `O(n)`
- Final sum: `O(n)`

Final result:

- `O(n * C + n) = O(n * C)`

### Space complexity

- Memo table: `O(n * C)`
- Recursion stack: `O(n)`
- Selected item list: `O(n)`

Final result:

- `O(n * C + n) = O(n * C)`

## 4. Final summary

This implementation is the standard pseudo-polynomial dynamic programming solution for 0/1 knapsack.

- Time: `O(n * C)`
- Space: `O(n * C)`

This is efficient when the capacity is not extremely large. It is much better than the naive solution, which would try all subsets of items and cost exponential time:

- Naive brute force: `O(2^n)`
- Memoized DP: `O(n * C)`

The tradeoff is that the algorithm depends on the numeric capacity value `C`, so it is pseudo-polynomial rather than purely polynomial in the size of the input.
