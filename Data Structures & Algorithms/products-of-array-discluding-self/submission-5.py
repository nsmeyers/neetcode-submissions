class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []

        product = 1

        for i in range(len(nums)):
            if i == 0:
                res.append(product)
            else:
                product *= nums[i - 1]
                res.append(product)

        product = 1

        for i in range (len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                continue
            else:
                product *= nums[i + 1]
                res[i] *= product

        return res