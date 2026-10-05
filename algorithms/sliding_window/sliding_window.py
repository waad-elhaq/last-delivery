from algorithms.quick_sort.quicksort import quick_sort


def select_commandes(commandes, max_capacity):
    """
    Select the best group of commandes for a vehicle.

    The commandes are first sorted by volume.
    A sliding window is then used to find valid groups
    whose total volume does not exceed max_capacity.

    The group with the highest total priority is selected.

    If two groups have the same priority, the one using
    more vehicle capacity is selected.

    Returns:
        selected_commandes
        total_priority
        total_volume
    """

    if max_capacity <= 0 or not commandes:
        return [], 0, 0

    sorted_commandes = quick_sort(commandes)
    left = 0

    current_volume = 0
    current_priority = 0

    best_commandes = []
    best_priority = 0
    best_volume = 0

    for right in range(len(sorted_commandes)):

        # Add the new commande to the window
        current_volume += sorted_commandes[right].volume
        current_priority += sorted_commandes[right].priority

        while current_volume > max_capacity and left <= right:

            current_volume -= sorted_commandes[left].volume
            current_priority -= sorted_commandes[left].priority

            left += 1

        if current_volume <= max_capacity:

            if current_priority > best_priority:

                best_commandes = sorted_commandes[left:right + 1].copy()
                best_priority = current_priority
                best_volume = current_volume

            # Same priority -> prefer better capacity usage
            elif (
                current_priority == best_priority
                and current_volume > best_volume
            ):

                best_commandes = sorted_commandes[left:right + 1].copy()
                best_volume = current_volume

    return best_commandes, best_priority, best_volume