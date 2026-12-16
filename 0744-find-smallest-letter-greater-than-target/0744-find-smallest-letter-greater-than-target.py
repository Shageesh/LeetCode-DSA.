class Solution:
    def nextGreatestLetter(self, letters: List[str], target: str) -> str:
        l,r=0,len(letters)-1
        if target>=letters[r]:
            return letters[l]
        while l<r:
            mid=(l+r)//2

            if letters[mid]==target:
                l=mid+1
            elif ord(letters[mid])>ord(target):
                r=mid
            else:
                l=mid+1
        return letters[l]