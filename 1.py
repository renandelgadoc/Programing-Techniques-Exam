def count_pairs(arr):
    i = 0
    j = len(arr) - 1
    count = 0
    if j < 1:
        return count
    while i < j:
        summ = arr[i] + arr[j]
        if (summ == 0):
            k = i+1
            while k < j and arr[k] == arr[i]:
                k += 1
            l = j - 1
            while l >= k and arr[l] == arr[j]:
                l -= 1
            count += (k - i) * (j - l)
            i = k
            j = l
        elif (summ < 0):
            i += 1
        else:
            j -= 1
    return count

def run_tests():
    test_cases = [
        ([], 0, "Empty array"),
        ([1, 2, 3, 4], 0, "No pairs"),
        ([-2, -1, 0, 1, 2], 2, "Two pairs: (-2,2), (-1,1)"),
        ([-5, -3, -2, -1, 0, 1, 2, 3, 5], 4, "Four pairs: (-5,5), (-3,3), (-2,2), (-1,1)"),
        ([0, 0, 0], 2, "One (0,0) pair"),
        ([-2, -2, -1, -1, 0, 1, 1, 2, 2], 8, "With duplicates: (-2,2), (-1,1)"),
        ([-3, -2, -1, 1, 2, 3], 3, "Three pairs: (-3,3), (-2,2), (-1,1)"),
        ([0], 0, "Single zero"),
        ([1, 2, 3, 4, 5], 0, "All positive"),
        ([-5, -4, -3, -2, -1], 0, "All negative")
    ]

    for i, (arr, expected, description) in enumerate(test_cases, 1):
        result = count_pairs(arr)
        status = "PASS" if result == expected else "FAIL"
        print(f"Test {i}: {description}\n  Input: {arr}\n  Expected: {expected}, Got: {result} -> {status}\n")

# Example call (assuming your function is defined):
run_tests()
