def second_largest(numbers):
    max = None
    sec = None
    for n in numbers:
        if max is None or n > max:
            sec = max
            max = n
        elif n != max and (sec is None or n > sec):
            sec = n
    return sec
numbers = [12, 5, 20, 8, 20, 15, 12]
print(second_largest(numbers))
print(second_largest([7, 7, 7]))