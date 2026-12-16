class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        row,c=len(matrix),len(matrix[0])

        l,r=0,(row*c)-1

        while l<=r:
            mid=(l+r)//2

            rr=mid//c
            cc=mid%c

            if matrix[rr][cc]==target:
                return True
            elif matrix[rr][cc]>target:
                r=mid-1
            else:
                l=mid+1
        return False
