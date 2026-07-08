class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        ## will store the freq of both arrays in freq1 and freq2
        ##if both freq are equal then its a valid anagram
        freq1 = {}
        freq2 = {}
        for ch1 in s:
            freq1[ch1] = freq1.get(ch1,0)+1
        for ch2 in t:
            freq2[ch2] = freq2.get(ch2,0)+1
        if freq1 == freq2:
            return True
        else:
            return False
        