import random

class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
    
        def partition(arr,low,high):
            rand_idx = random.randint(low, high)
            arr[rand_idx], arr[high] = arr[high], arr[rand_idx]
            pivot=arr[high]
            j=low
            i=low-1
            while j<high:
                if arr[j]>=pivot:
                    j+=1
                else:
                    i+=1
                    arr[i],arr[j]=arr[j],arr[i]
                    j+=1
            arr[i+1],arr[high]=arr[high],arr[i+1]
            return i+1
            
        def quickSort(arr, low, high):
            if low<high:
                p=partition(arr,low, high)
                quickSort(arr,low,p-1)
                quickSort(arr,p+1,high)        
        quickSort(nums, 0, len(nums)-1)
        return nums
