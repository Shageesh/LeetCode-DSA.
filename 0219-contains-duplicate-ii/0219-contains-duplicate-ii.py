class Solution:
    def containsNearbyDuplicate(self, nums, k):
        fr={}
        l=0
        for i in range(len(nums)):
            fr[nums[i]]=fr.get(nums[i],0)+1
            if fr[nums[i]]>1:
                return True
            
            if i-l==k:
                fr[nums[l]]-=1
                l+=1
        return False
