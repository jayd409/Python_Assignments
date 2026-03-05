def stone_piles(n):
    piles = []
    current = 2
    while current < n:
        piles.append(current)
        current = current + 2
    return piles

n = 7
result = stone_piles(n)
print("Stones in each pile:", result)