class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        right_max = -9999999
        
        for i in range(len(arr)-1, -1, -1):
            num = arr[i]
            arr[i] = right_max
            right_max = max(right_max, num)
        
        arr[len(arr)-1] = -1
        
        return arr