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

'''
is_strictly_increasing(nums) returns whether every element after the first is strictly greater than the
element immediately before it. An equal or decreasing adjacent pair makes the result False . An empty list or
a list of one element returns True .
'''
def is_strictly_increasing(nums):
    if len(nums) <= 1:
        return True
    for i in range(1, len(nums)):
        if nums[i] <= nums[i - 1]:
            return False
    return True
is_strictly_increasing([-3, 0, 4])
print("assignment 2. is_strictly_increasing for [-3, 0, 4] is:", is_strictly_increasing([-3, 0, 4]))
is_strictly_increasing([1, 4, 4, 8])
print("assignment 2. is_strictly_increasing for [1, 4, 4, 8] is:", is_strictly_increasing([1, 4, 4, 8]))
is_strictly_increasing([1, 4, 2])
print("assignment 2. is_strictly_increasing for [1, 4, 2] is:", is_strictly_increasing([1, 4, 2]))
is_strictly_increasing([7])
print("assignment 2. is_strictly_increasing for [7] is:", is_strictly_increasing([7]))
is_strictly_increasing([])
print("assignment 2. is_strictly_increasing for [] is:", is_strictly_increasing([]))


def unique_in_order(nums):
    num_list = []
    for i in range(len(nums)):
        if nums[i] not in num_list:
            num_list.append(nums[i])
    return num_list

'''first_unique_index(text) returns the zero-based index of the first character that occurs exactly once in the
entire string. If every character repeats or the string is empty, return -1 .'''
def first_unique_index(text):
    for i in range(len(text)):
        if text.count(text[i]) == 1:
            return i
    return -1