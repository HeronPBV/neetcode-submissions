class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        
        for i in range(len(arr)):
            right_max = -9999999
        
            for index in range(i+1, len(arr)):
                right_max = max(right_max, arr[index])
        
            arr[i] = right_max
        
        arr[len(arr)-1] = -1
        
        return arr