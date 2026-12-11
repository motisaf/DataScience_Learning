def steps_zero(num):
    count_steps=0
    while num != 0:
        if num % 2 == 0:
            num = num // 2
        else:
            num -= 1
        count_steps += 1
    return count_steps
