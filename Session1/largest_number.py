def largestnumber(listA):
    largest = listA[0]
    for num in listA:
        if num > largest:
            largest = num
    return largest
