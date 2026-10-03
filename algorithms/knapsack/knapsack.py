def knapsack(commandes, capacity):

    n = len(commandes)

    # memo[(cmd, remaining_capacity)] = maximum priority
    memo = {}

    def solve(cmd, remaining_capacity):
        # No commands left or no capacity left
        if cmd == 0 or remaining_capacity == 0:
            return 0

        key = (cmd, remaining_capacity)

        if key in memo:
            return memo[key]

        commande = commandes[cmd - 1]

        if commande.volume > remaining_capacity:
            result = solve(cmd - 1, remaining_capacity)

        else:
            skip = solve(cmd - 1, remaining_capacity)

            take = (commande.priority + solve(cmd - 1, remaining_capacity - commande.volume))

            result = max(skip, take)

        memo[key] = result
        return result

    selected_commandes = []
    remaining_capacity = capacity

    for i in range(n, 0, -1):
        commande = commandes[i - 1]

        if commande.volume <= remaining_capacity:

            skip = solve(i - 1, remaining_capacity)

            take = (
                commande.priority
                + solve(
                    i - 1,
                    remaining_capacity - commande.volume
                )
            )

            if take > skip:
                selected_commandes.append(commande)
                remaining_capacity -= commande.volume


    total_volume = capacity - remaining_capacity

    total_priority = sum(commande.priority for commande in selected_commandes)

    return selected_commandes, total_volume, total_priority
