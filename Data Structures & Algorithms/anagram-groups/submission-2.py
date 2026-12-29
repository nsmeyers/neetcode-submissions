class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hashmap = {}

        for _str in strs:
            count = [0] * 26

            for char in _str:
                count[ord(char) - ord("a")] += 1

            key = tuple(count)
            
            if key in hashmap:
                hashmap[key].append(_str)
            else:
                hashmap[key] = [_str]

        return list(hashmap.values())
