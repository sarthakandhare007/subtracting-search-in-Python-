def subtracting_search(arr, key):
    n = len(arr)
    pos = n - 1   # start from last element

    while pos >= 0 and arr[pos] > key:
        pos -= (arr[pos] - key)   # subtract difference

    if pos >= 0 and arr[pos] == key:
        return pos   # element found
    return -1   # not found


# Example usage
arr = [2, 4, 6, 8, 10, 12, 14, 16]
key = int(input("Enter element to search: "))

result = subtracting_search(arr, key)

if result != -1:
    print(f"Element {key} found at index {result}")
else:
    print(f"Element {key} not found")
