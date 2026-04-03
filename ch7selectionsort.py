def selection_sort(arr):
    n = len(arr)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
        print(f"Pass {i}: {[round(x, 2) for x in arr]}")
    return arr

# Numbers hardcoded inside the code
arr = [3.5, 1.2, 4.8, 0.9, 2.1]

print("Original array:", arr)
print("\nSorting process:")
sorted_arr = selection_sort(arr)
print("\nFinal sorted array:", [round(x, 2) for x in sorted_arr])