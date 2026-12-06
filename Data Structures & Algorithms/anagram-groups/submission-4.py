class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        distribution = defaultdict(list)
        for word in strs:
            counter = [0] * 26
            for i in range(len(word)):
                counter[ord(word[i]) - ord('a')] += 1
            distribution[tuple(counter)].append(word)
        return list(distribution.values())