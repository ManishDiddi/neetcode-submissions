class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        hash = {}
        for i in range(0,len(nums)):
            hash[nums[i]] = hash.get(nums[i],0) + 1
        
        for key, value in hash.items():
            if value > 1:
                return True
        return False