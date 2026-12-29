class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for x in strs:
            y = "".join(sorted(x))
            if y in hashmap:
                hashmap[y].append(x)
            else:
                hashmap[y] = [x]

        return [v for v in hashmap.values()]
