class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        ## counting freq and elements in hashtable
        freq = {}
        for num in nums:
            freq[num] = freq.get(num,0)+1
        for x in freq:
            if freq[x] > 1:
                return True
        return False
        