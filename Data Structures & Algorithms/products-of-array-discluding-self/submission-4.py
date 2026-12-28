class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        # for i in range(len(nums)):
        #     product = 1
        #     for j in range(i):
        #         product *= nums[j]
        #     for k in range(i+1,len(nums)):
        #         product *= nums[k]
        #     output.append(product)

        # left_product_hash, left_product = {}, 1
        # right_product_hash, right_product = {}, 1
        # i, j = 0, len(nums)-1
        # while i<len(nums) and j>=0:
        #     left_product *= nums[i]
        #     left_product_hash[i] = left_product
        #     right_product *= nums[j]
        #     right_product_hash[j] = right_product
        #     i += 1
        #     j -= 1
        
        # for i in range(len(nums)):
        #     if i == 0:
        #         res = right_product_hash[i+1]
        #     elif i == len(nums) - 1:
        #         res = left_product_hash[i-1]
        #     else:
        #         res = left_product_hash[i-1] * right_product_hash[i+1]
        #     output.append(res)
        res = [1] * (len(nums))

        prefix = 1
        for i in range(len(nums)):
            res[i] *= prefix
            prefix *= nums[i]
        postfix = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= postfix
            postfix *= nums[i]

        return res

        