class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        distribution: dict[tuple, list[str]] = {}
        for word in strs:
            counter = [0] * 26
            for i in range(len(word)):
                counter[ord(word[i]) - ord('a')] += 1
            if tuple(counter) not in distribution:
                distribution[tuple(counter)] = [word]
            else:
                distribution[tuple(counter)] += [word]
        
        return [anagram for anagram in distribution.values()]