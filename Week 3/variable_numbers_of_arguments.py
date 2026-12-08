def our_max(*numbers):
    biggest = numbers[0]

    for value in numbers:
        if value > biggest:
            biggest = value

    return biggest


print(our_max(5, 4, 3, 2, 43, 2))