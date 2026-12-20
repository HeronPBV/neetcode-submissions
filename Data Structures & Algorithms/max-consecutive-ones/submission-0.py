class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0
        ones_in_a_row = 0

        for num in nums:
            if num == 1:
                ones_in_a_row += 1
            else:
                max_ones = max(max_ones, ones_in_a_row)
                ones_in_a_row = 0
        
        max_ones = max(max_ones, ones_in_a_row)
        ones_in_a_row = 0

        return max_ones