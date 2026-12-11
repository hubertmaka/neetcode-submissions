class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        top_k = []
        counts = Counter(nums)
        values = heapq.nlargest(k, counts.values())
        for key, val in counts.items():
            if val in values:
                top_k.append(key)
        return top_k
        
