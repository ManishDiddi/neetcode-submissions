class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # seen = set(nums)
        # res = 0
        # for num in nums:
        #     curr, streak = num, 0
        #     while curr in seen:
        #         curr += 1
        #         streak += 1
        #     res = max(res, streak)
        # return res

        seen = set(nums)
        res = 0

        for num in seen:
            if num - 1 in seen:
                continue
            else:
                curr = num
                streak = 0
                while curr in seen:
                    streak += 1
                    curr += 1
                res = max(streak, res)
        return res
