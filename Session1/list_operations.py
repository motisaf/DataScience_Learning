def count_in_range(nums, low, high):
    count = 0
    for num in nums:
        if low <= num <= high:
            count += 1
    return count


def is_strictly_increasing(nums):
    if len(nums) <= 1:
        return True
    for i in range(1, len(nums)):
        if nums[i] <= nums[i - 1]:
            return False
    return True


def unique_in_order(nums):
    num_list = []
    for i in range(len(nums)):
        if nums[i] not in num_list:
            num_list.append(nums[i])
    return num_list


def sum_at_even_indices(nums):
    Total = 0
    for i in range(0, len(nums), 2):
        Total += nums[i]
    return Total


def last_index_of(nums, target):
    for i in range(len(nums) - 1, -1, -1):
        if nums[i] == target:
            return i
    return -1


def last_index_of(nums, target):
    for i in range(0, len(nums)):
        if nums[i] == target:
            return i
    return -1
