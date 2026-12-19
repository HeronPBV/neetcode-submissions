import heapq
from typing import List


def get_reverse_sorted(nums: List[int]) -> List[int]:
    nums_negative = [- num for num in nums]
    heapq.heapify(nums_negative)
    nums_reverse = []
    for _ in range(len(nums_negative)):
        nums_reverse.append(-heapq.heappop(nums_negative))
    return nums_reverse





# do not modify below this line
print(get_reverse_sorted([1, 2, 3]))
print(get_reverse_sorted([5, 6, 4, 2, 7, 3, 1]))
print(get_reverse_sorted([5, 6, -4, 2, 4, 7, -3, -1]))
