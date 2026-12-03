class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        m = {}
        for word in strs:
            count = [0] * 26
            for let in word:
                count[ord(let)-ord('a')] += 1
            m[tuple(count)] = m.get(tuple(count), []) + [word]
        return list(m.values())