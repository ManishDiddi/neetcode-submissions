class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        ans = []
        hash_map = {}
        for i in range(len(nums)):
            key = target - nums[i]
            if key in hash_map:
                ans.append(hash_map[key])
                ans.append(i)
                break
            hash_map[nums[i]] = i

        return ans
