"""
Exercise-1: Count unique elements
"""

def count_unique_elements(my_list: list) -> int:
    return len(set(my_list))


"""
Exercise-2: Remove duplicates
"""

def remove_duplicates(my_list: list) -> list:
    result = []
    for item in my_list:
        if item not in result:
            result.append(item)
    return result


"""
Exercise-3: Reverse a list
"""

def reverse_list(my_list: list) -> list:
    return my_list[::-1]


"""
Exercise-4: Find the maximum value in a list
"""

def max_value(my_list: list) -> int:
    return max(my_list)


"""
Exercise-5: Find the minimum value in a list
"""

def min_value(my_list: list) -> int:
    return min(my_list)


"""
Exercise-6: Sum all values in a list
"""

def sum_values(my_list: list) -> int:
    total = 0
    for value in my_list:
        total += value
    return total


"""
Exercise-7: Find the average of a list
"""

def average(my_list: list) -> float:
    if not my_list:
        return 0.0
    return sum_values(my_list) / len(my_list)


"""
Exercise-8: Find the index of an element in a list
"""

def find_index(my_list: list, element: int) -> int:
    for index in range(len(my_list)):
        if my_list[index] == element:
            return index
    return -1


"""
Exercise-9: Check if a list is sorted
"""

def is_sorted(my_list: list) -> bool:
    for index in range(1, len(my_list)):
        if my_list[index] < my_list[index - 1]:
            return False
    return True


"""
Exercise-10: Count the frequency of an element in a list
"""

def count_frequency(my_list: list, element: int) -> int:
    count = 0
    for value in my_list:
        if value == element:
            count += 1
    return count


"""
Exercise-11: Find the mode of a list
"""

def find_mode(my_list: list) -> int:
    if not my_list:
        return None
    counts = {}
    for value in my_list:
        counts[value] = counts.get(value, 0) + 1
    return max(counts, key=counts.get)


"""
Exercise-12: Remove all occurrences of an element in a list
"""

def remove_all(my_list: list, element: int) -> list:
    result = []
    for value in my_list:
        if value != element:
            result.append(value)
    return result


"""
Exercise-13: Rotate a list to the left by k positions
"""

def rotate_left(my_list: list, k: int) -> list:
    if not my_list:
        return []
    k = k % len(my_list)
    return my_list[k:] + my_list[:k]


"""
Exercise-14: Rotate a list to the right by k positions
"""

def rotate_right(my_list: list, k: int) -> list:
    if not my_list:
        return []
    k = k % len(my_list)
    if k == 0:
        return my_list[:]
    return my_list[-k:] + my_list[:-k]


"""
Exercise-15: Find the intersection of two lists
"""

def find_intersection(list1: list, list2: list) -> list:
    result = []
    for value in list1:
        if value in list2 and value not in result:
            result.append(value)
    return result


"""
Exercise-16: Find the union of two lists
"""

def find_union(list1: list, list2: list) -> list:
    result = []
    for value in list1 + list2:
        if value not in result:
            result.append(value)
    return result


"""
Exercise-17: Find the difference of two lists
"""

def find_difference(list1: list, list2: list) -> list:
    result = []
    for value in list1:
        if value not in list2:
            result.append(value)
    return result
