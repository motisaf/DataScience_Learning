'''
1. count_in_range(nums, low, high) returns the number of elements in nums whose value is between low and
high , inclusive. Each appearance of a qualifying number counts. An empty list returns 0 .
'''

def count_in_range(nums, low, high):
    count = 0
    for num in nums:
        if low <= num <= high:
            count += 1
    return count

array = [1, 2, 3, 4, 5, 6, 7, 8, 9]
result = count_in_range(array, 3, 7)
print("assignment 1. Count in range for", array, " for low:", 3, "and high:", 7, "is:", result)