def find_duplicates(number):
    a = []
    b = []
    for n in number:
        if n in a:
            if not (n in b):
                b.append(n)
        else:
            a.append(n)
    return b
numbers = [5, 2, 8, 5, 3, 2, 5, 9]
print(find_duplicates(numbers))