class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        r = len(nums) - 1
        l = 0
        middle = 5

        while l <= r:

            middle = ((l+r)//2) 

            if nums[middle] == target:
                return middle

            elif nums[middle] >= target:
                r = middle - 1
                middle = (l + r)//2

            else:
                l = middle + 1
                middle = (l+r)//2

        return -1