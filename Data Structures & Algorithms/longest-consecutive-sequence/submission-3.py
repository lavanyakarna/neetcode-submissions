class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set=set(nums)
        length=0
        for i in num_set:
            if i-1 not in num_set:
                count=1
                while i+count in num_set:
                    count+=1
                length=max(length,count)
        return length