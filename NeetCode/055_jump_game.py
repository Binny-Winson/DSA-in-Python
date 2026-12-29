def array_stepper(numbers):
    max_reach = 0

    for i in range(len(numbers)):
        if i > max_reach:
            return False

        max_reach = max(max_reach, i + numbers[i])

        if max_reach >= len(numbers) - 1:
            return True
    return False


# Test cases

print(array_stepper([1, 1, 1, 1, 1, 0]))  # -> True
print(array_stepper([1, 1, 1, 1, 0, 0]))  # -> False
