def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
        print(f"Pass {i}: {[round(x, 2) for x in arr]}")
    return arr

#Test with robot distances
print("=== Test 1; Robot distances ===") 
robot_distances = [2.3, 0.8, 4.1, 1.5, 3.7]
print("Original: ", robot_distances)
print("\nSorting process:") 
sorted_robots = insertion_sort(robot_distances.copy())
print("\nSorted: ", [round(x, 2) for c in sorted_robots])

#Edge cases
print("\n" + "="*50)
print("=== Edge cases ===")

#Edge case 1: Empty list
print("\n1. Empty list []")
empty_list = []
print("Original:", empty_list)
print("Sorted: ", insertion_sort(empty_list))

#Edge case 2: Single element
print("\n2. Single element [42]")
single = [42]
print("Original:", single)
print("Sorted: ", insertion_sort(single))

#Edge case 3:Already sorted list
print("\n3. Already sorted [1, 2, 3, 4, 5]")
sorted_list = [1, 2, 3, 4, 5]
print("Original:", sorted_list)
print("Sorted: ", insertion_sort(sorted_list))

#Edge case 4: List with duplicates
print("\n4. List with duplicates [3, 1, 4, 1, 5, 9, 2, 6, 5]")
duplicates = [3, 1, 4, 1, 5, 9, 2, 6, 5]
print("Original: ", duplicates)
print("\nSorting process:")
sorted_dupes = insertion_sort(duplicates.copy())
print("\nSorted: ", sorted_dupes)