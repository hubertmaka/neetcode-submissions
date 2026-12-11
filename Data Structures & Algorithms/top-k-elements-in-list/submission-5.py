class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        top_k = []
        for i in nums:
            counts[i] += 1

        values = heapq.nlargest(k, counts.values())
        for key, val in counts.items():
            if val in values:
                print(val)
                top_k.append(key)
        return top_k
        
