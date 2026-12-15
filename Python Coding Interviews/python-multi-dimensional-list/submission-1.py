from typing import List


def find_max_in_each_list(nested_arr: List[List[int]]) -> List[int]:
    list_of_maximuns = []

    for arr in nested_arr:
        max_el = 0
        for el in arr:
            max_el = max(max_el, el)
        list_of_maximuns.append(max_el)
    
    return list_of_maximuns


# do not modify below this line
print(find_max_in_each_list([[1, 2], [3, 4, 2]]))
print(find_max_in_each_list([[1, 2, 3], [4, 5, 6], [7, 8, 9]]))
print(find_max_in_each_list([[5, 6, 2, 8], [9], [9, 10], [11, 10, 11]]))
print(find_max_in_each_list([[10, 2, 3], [5, 1, 4], [2, 3]]))
