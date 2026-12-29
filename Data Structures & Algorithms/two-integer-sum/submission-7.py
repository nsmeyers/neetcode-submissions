class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {}

        for i in range(len(nums)):
            if nums[i] in hashmap:
                hashmap[nums[i]].append(i)
            else:
                hashmap[nums[i]] = [i]

        for n in nums:
            if target - n in hashmap:
                if (target - n) == n and len(hashmap[n]) >= 2:
                    return [hashmap[n][0], hashmap[n][1]]
                elif (hashmap[n][0] != hashmap[target - n][0]):
                    return [hashmap[n][0], hashmap[target - n][0]]
                else:
                    continue