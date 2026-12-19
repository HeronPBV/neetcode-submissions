import heapq
from typing import List


def heap_pop(heap: List[int]) -> List[int]:
    pop_list = []
    n = len(heap)
    for _ in range(n):
        pop_list.append(heapq.heappop(heap))
    return pop_list

# do not modify below this line
print(heap_pop([1, 2, 3]))
print(heap_pop([1, 3, 2]))
print(heap_pop([6, 7, 8, 12, 9, 10]))
