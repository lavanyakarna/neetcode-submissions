class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count={}
        for i in nums:
            if i in count:
                count[i]+=1
            else:
                count[i]=1

        bucket=[[] for i in range(len(nums)+1)]
        for i in count:
            freq=count[i]
            bucket[freq].append(i)

        ans=[]
        for i in range(len(bucket)-1,0,-1):
            for j in bucket[i]:
                ans.append(j)
                if len(ans)==k:
                    return ans 