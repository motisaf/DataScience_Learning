def isduplicate1(listA):
    issduplicate=False

    for i in range(len(listA)):
        for j in range(i + 1, len(listA)):
            if listA[i] == listA[j]:
                issduplicate=True
                break
    
    return issduplicate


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


def is_duplicate4(listA):
    return len(set(listA)) != len(listA)
