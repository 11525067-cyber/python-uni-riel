def find_force(distances, forces, target):
    left, right = 0, len(distances) - 1
    
    while left <= right:
        mid = (left + right) // 2
        
        if distances[mid] == target:
            return forces[mid]
        elif distances[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return None  # if not found

# Example
distances = [0.5, 1.0, 1.5, 2.0, 2.5]
forces = [10, 20, 30, 40, 50]

print(find_force(distances, forces, 2.0))  # Output: 40
print(find_force(distances, forces, 1.7))