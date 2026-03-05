arr = [1, 2, 3, 4, 5]
k = 6
pair_count = 0

for i in range(len(arr)):
    for j in range(i + 1, len(arr)):
        if arr[i] + arr[j] == k:
            pair_count = pair_count + 1

print("Pair count:", pair_count)