class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seenFreq = defaultdict(int)
        bucket = [[] for _ in range(len(nums))]
        for n in nums:
            seenFreq[n] += 1
        for key,value in seenFreq.items():
            bucket[value-1].append(key)
        result = []
        for i in range(len(nums)-1,-1,-1):
            for e in bucket[i]:
                if k==0:
                    return result
                result.append(e)
                k -= 1
                
        return result