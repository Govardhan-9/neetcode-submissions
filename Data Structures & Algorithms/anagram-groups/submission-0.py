class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        AnagramsGroup = defaultdict(list)
        for s in strs:
            freqc = [0]*26
            for ch in s:
                freqc[ord(ch)-ord('a')] += 1

            key = tuple(freqc)
            AnagramsGroup[key].append(s)
    
        return list(AnagramsGroup.values())
