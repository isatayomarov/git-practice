"""
Exercise-1: Longest Consecutive Sequence
"""

def longest_consecutive(my_list: list[int]) -> int:
    numbers = set(my_list)
    longest = 0
    for number in numbers:
        if number - 1 not in numbers:
            length = 1
            current = number
            while current + 1 in numbers:
                current += 1
                length += 1
            if length > longest:
                longest = length
    return longest


"""
Exercise-2: Find missing number
"""

def find_missing(my_list: list[int]) -> int:
    if not my_list:
        return None
    expected = set(range(1, max(my_list) + 1))
    missing = expected - set(my_list)
    if not missing:
        return None
    return min(missing)


"""
Exercise-3: Find duplicate number
"""

def find_duplicate(my_list: list[int]) -> int:
    seen = set()
    for number in my_list:
        if number in seen:
            return number
        seen.add(number)
    return None


"""
Exercise-4: Group Anagrams
"""

def group_anagrams(words: list[str]) -> list[list[str]]:
    groups = {}
    for word in words:
        key = ''.join(sorted(word))
        if key not in groups:
            groups[key] = []
        groups[key].append(word)
    return list(groups.values())
