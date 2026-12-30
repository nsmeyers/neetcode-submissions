class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hashmap = {}

        for num in nums:
            if num not in hashmap:
                hashmap[num] = 0
            hashmap[num] += 1

        nums_sorted = sorted(hashmap.items(), key=lambda x: x[1], reverse=True)

        output = []
        for i in range(k):
            output.append(nums_sorted[i][0])

        return output