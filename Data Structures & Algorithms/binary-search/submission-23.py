class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        r = len(nums) - 1
        l = 0
        middle = 5

        if nums[r] == target:
                return r
        if nums[l] == target:
            return l

        while l < r -1:

            middle = ((l+r)//2) 

            if nums[middle] == target:
                return middle

            elif nums[middle] >= target:
                r = middle
                middle = (l + r)//2

            else:
                l = middle
                middle = (l+r)//2

        return -1