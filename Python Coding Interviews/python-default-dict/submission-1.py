from collections import defaultdict
from typing import List, Dict


def count_chars(s: str) -> Dict[str, int]:
    chars_count = defaultdict(int)
    for char in s:
        chars_count[char] += 1
    return chars_count


def nested_list_to_dict(nums: List[List[int]]) -> Dict[int, List[int]]:
    nums_list = defaultdict(List)
    for numbers in nums:
        first_number = numbers[0]
        if first_number in nums_list:
            numbers.pop(0)
            nums_list[first_number].append(numbers)
        else:
            numbers.pop(0)
            nums_list[first_number] = numbers
    return nums_list


# do not modify below this line
print(count_chars("hello"))
print(count_chars("helloworld"))
print(count_chars("areallylongstringwhyareyoureadingthishahalol"))

print(nested_list_to_dict([[1, 2, 3], [4, 5, 6], [1, 4]]))
print(nested_list_to_dict([[1, 2, 3, 4], [4, 5, 6, 7], [1, 4, 5, 6]]))
print(nested_list_to_dict([[5, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8, 9]]))
print(nested_list_to_dict([[3, 2, 3, 4, 5], [4, 5, 6, 7, 8], [5, 6, 7, 8]]))
