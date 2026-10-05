def quick_sort(commandes):

    if len(commandes) <= 1:
        return commandes.copy()

    pivot = commandes[len(commandes) // 2]

    smaller = []
    equal = []
    greater = []

    for commande in commandes:
        if commande.volume < pivot.volume:
            smaller.append(commande)

        elif commande.volume > pivot.volume:
            greater.append(commande)

        else:
            equal.append(commande)

    return (
        quick_sort(smaller)
        + equal
        + quick_sort(greater)
    )