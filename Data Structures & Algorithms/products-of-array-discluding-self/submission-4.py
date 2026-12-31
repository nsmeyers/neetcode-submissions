class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1] * len(nums)
        hashmap = {}

        for num in nums:
            hashmap[num] = 1 + hashmap.get(num, 0)

        for i, num in enumerate(nums):
            for k, v in hashmap.items():
                if k == num:
                    v = v - 1
                res[i] *= k**v

        return res