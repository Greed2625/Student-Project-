def avg(grades):
    total = 0
    for g in grades:
        total = total + g
    return total / len(grades)


def max(grades):
    biggest = grades[0]
    for g in grades:
        if g > biggest:
            biggest = g
    return biggest


def min(grades):
    smallest = grades[0]
    for g in grades:
        if g < smallest:
            smallest = g
    return smallest