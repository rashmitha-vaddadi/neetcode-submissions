class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hashmap = {} ##this will store the index and respective element 
        for i in range(len(nums)):
            complement = target - nums[i]
            if complement in hashmap:
                return [hashmap[complement],i]
            hashmap[nums[i]] = i
        