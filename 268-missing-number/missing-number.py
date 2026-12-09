class Solution:
    def missingNumber(self, arr: list[int]) -> int:
        arr.sort()
        l=len(arr)

        for i in range(0,l-1):
            if arr[i]+1!=arr[i+1]:
                return arr[i]+1
        else:
            if arr[0]!=0:
                return 0
            else:
                return len(arr)