def sum_possible(amount, numbers):
    if amount < 0:
        return False
    if amount == 0:
        return True
    if amount >= 1:
        for i in numbers:
            if sum_possible(amount - i, numbers) == True:
                return True
        return False


print(sum_possible(8, [5, 12, 4]))
print(sum_possible(15, [6, 2, 10, 19]))
print(sum_possible(13, [6, 2, 1]))
