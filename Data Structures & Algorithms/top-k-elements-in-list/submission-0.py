class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        ##counting freq
        freq = {}
        count = [[]for i in range(len(nums)+1)]
        for num in nums:
            freq[num] = freq.get(num,0)+1      
        for i,c in freq.items():
            count[c].append(i)
        res = []
        for i in range(len(count)-1,0,-1):
            for n in count[i]:
                res.append(n)
                if len(res) == k:
                    return res
