class Solution:
    def mergiesort(self,arr,low,mid,high):
        temp = []
        i = low
        j = mid+1
        while(i<=mid and j<=high):
            if arr[i]<=arr[j]:
                temp.append(arr[i])
                i+=1
            else:
                temp.append(arr[j])
                j+=1
        while(i<=mid):
            temp.append(arr[i])
            i+=1
        while(j<=high):
            temp.append(arr[j])
            j+=1
        for i in range(low,high+1):
            arr[i] = temp[i-low]
    def mergie(self,arr,low,high):
        if low>=high : return
        mid = (low+high)//2
        self.mergie(arr,low,mid)
        self.mergie(arr,mid+1,high)
        self.mergiesort(arr,low,mid,high)
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        for i in range(n):
            nums1[m+i] = nums2[i]
        self.mergie(nums1,0,m+n-1)
        return nums1