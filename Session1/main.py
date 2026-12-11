'''in class assignment:Find the largest number in a non-empty list'''

def largestnumber(listA):
    largest = listA[0]
    for num in listA:
        if num > largest:
            largest = num
    return largest
print(largestnumber([1, 10, 3, 4, 5, 6, 7, 8, 9]))

def isduplicate1(listA):
    issduplicate=False

    for i in range(len(listA)):
        for j in range(i + 1, len(listA)):
            if listA[i] == listA[j]:
                issduplicate=True
                break
    
    return issduplicate
print(isduplicate1([ 4, 5, 6, 7, 8, 9]))

def is_duplicate2(listA):
    counts = {}
    for item in listA:
        counts[item] = counts.get(item, 0) + 1
        if counts[item] > 1:
            return True
    return False

def is_duplicate3(listA):
    for i in range(len(listA)):
        if listA.count(listA[i]) > 1:
            return True
    return False

print(is_duplicate3([4, 5, 6, 7, 8, 9]))  
print(is_duplicate3([4, 5, 6, 4])) 

def is_duplicate4(listA):
    return len(set(listA)) != len(listA)

print(is_duplicate4([4, 5, 6, 7, 8, 9]))  
print(is_duplicate4([4, 5, 6, 4])) 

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

'''unique_in_order(nums) returns a new list containing each distinct integer once, in the order it first appears in
nums . Leave the input list intact. An empty list returns a new empty list.'''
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

def sum_at_even_indices(nums):
    Total = 0
    for i in range(0, len(nums), 2):
        Total += nums[i]
    return Total
print("sum_at_even_indices([]):", sum_at_even_indices([]))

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

def count_vowels(test):
    vowels=['a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U']
    count=0
    for text in test:
        if text in vowels:
            count += 1
    return count
def count_vowels(test):
    vowels=['a', 'e', 'i', 'o', 'u']
    count=0
    test=test.lower()
    for text in test:
        if text in vowels:
            count += 1
    return count

def steps_zero(num):
    count_steps=0
    while num != 0:
        if num % 2 == 0:
            num = num // 2
        else:
            num -= 1
        count_steps += 1
    return count_steps
'''is_phrase_palindrome(text) : ignore spaces and letter case. Keep all digits. Return whether the remaining
characters read the same from left to right and right to left. An empty string or a string containing only
spaces returns True .'''
def is_phrase_palindrome(text):
    text = text.replace(" ", "").lower()
    for i in range(len(text) // 2):
        if text[i] != text[len(text) - 1 - i]:
            return False
    return True
def is_phrase_palindrome1(text):
    cleaned = text.replace(" ", "").lower()
    return cleaned == cleaned[::-1]

def common(listA,listB):
    return list(set(listA) & set(listB))


'''Algorithm 10'''
'''common_values_in_order(left, right) returns the integers that appear in both lists. Include each qualifying
value once and in the order it first appears in left . Return a new list and leave both inputs intact'''

def common_values_in_order(left, right):
    common_values = []
    for num in left:
        if num in right and num not in common_values:
            common_values.append(num)
    return common_values

def common_values_in_order1(left, right):
    right_values = set(right)
    return list(dict.fromkeys(x for x in left if x in right_values))


'''Algorithm 11'''

def can_build_word(word, letters):
    for char in word:
        if word.count(char) > letters.count(char):
            return False
    return True

def can_build_word1(word, letters):
    counts = {}
    for char in letters:
        counts[char] = counts.get(char, 0) + 1

    for char in word:
        if counts.get(char, 0) == 0:
            return False
        counts[char] -= 1

    return True

'''Algorithm 12'''
def longest_increasing_run(nums):
    if not nums:
        return 0

    longest = 0
    count = 0
    previous = nums[0]

    for num in nums:
        if num > previous:
            count += 1
        else:
            count = 1
        previous = num

        if count > longest:
            longest = count

    return longest

'''longest_increasing_run(nums) returns the length of the longest contiguous run in which each number is
strictly greater than the one immediately before it. A run uses consecutive indices. An equal pair or a
decrease ends the current run. An empty list returns 0 .'''

def longest_increasing_run(nums):
    if not nums:
        return 0

    longest = 1
    current_run = 1

    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current_run += 1
        else:
            current_run = 1

        longest = max(longest, current_run)

    return longest
'''Algorithm 13'''
def newlist(left,right):
    newlist=left + right
    newlist.sort()
    return newlist

'''merge_sorted(left, right) : both input lists are sorted in nondecreasing order. Return a new sorted list
containing all items from both. Keep all copies of repeated values and leave the inputs intact.'''
def merge_sorted(left, right):
    merged = []
    i, j = 0, 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1

    while i < len(left):
        merged.append(left[i])
        i += 1

    while j < len(right):
        merged.append(right[j])
        j += 1

    return merged

'''algorithm 14'''

def best_gain(list):
    if not list:
        return 0
    gain=0
    max_gain=0
    newlist=list.copy()
    MAXlist=max(list)
    for num in list:
        if num<MAXlist:
            gain=MAXlist-num
        newlist.remove(num)
        if newlist:
            MAXlist=max(newlist)
            max_gain=max(max_gain,gain)
    return max_gain
''''''
def best_single_trade_gain(prices):
    if not prices:
        return 0

    cheapest = prices[0]
    max_gain = 0

    for price in prices:
        cheapest = min(cheapest, price)  # is today a new low?
        max_gain = max(max_gain, price - cheapest) # if I sell today, is it my best profit?

    return max_gain

def best_single_trade_gain(prices):
    max_gain = 0

    for i in range(len(prices)):              # buy day
        for j in range(i + 1, len(prices)):   # sell day, after buy
            gain = prices[j] - prices[i]
            if gain > max_gain:
                max_gain = gain

    return max_gain

'''algorithm 15'''

def pair_sum(nums, target):
    
    for num in nums:
        complement = target - num
        if complement in nums:
            return [nums.index(num), nums.index(complement)]
           
    return False

def pair_sum_indices(nums, target):
    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in nums[i + 1:]:
            j = nums.index(complement, i + 1)
            return [i, j]

    return []