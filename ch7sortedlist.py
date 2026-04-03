def merge(left, right):
    sorted_list = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            sorted_list.append(left[i])
            print("sorted_list left: ", sorted_list)
            i += 1
        else:
            sorted_list.append(right[j])
            print("sorted_list right: ", sorted_list)
            j += 1
    
    # add remaining elements (one of these will be empty)
    if i < len(left):
        sorted_list.extend(left[i:])
    if j < len(right):
        sorted_list.extend(right[j:])
    return sorted_list

def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    print("Mid: ", mid)
    print("Left half: ", arr[:mid])
    print("Right half: ", arr[mid:])
    
    left_half = merge_sort(arr[:mid])  # Fixed: use arr[:mid] for left half
    right_half = merge_sort(arr[mid:])  # Fixed: use arr[mid:] for right half
    return merge(left_half, right_half)

# Test the code
if __name__ == "__main__":
    # Test case 1: Unsorted array
    test_array = [38, 27, 43, 3, 9, 82, 10]
    print("Original array:", test_array)
    sorted_array = merge_sort(test_array)
    print("Sorted array:", sorted_array)