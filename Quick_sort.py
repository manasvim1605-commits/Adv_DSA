def quick_sort(arr,low,high,count):
    if low<high:
        count[0]+=1
        pivot=arr[low] # 1st element as pivot
        i=low
        j=high
        while i <j: 
            while i<high and arr[i]<=pivot:
                i+=1
            while j>low and arr[j]>pivot:
                j-=1
            if i<j:
                arr[i],arr[j]=arr[j],arr[i]
                count[1]+=1

        arr[low],arr[j]=arr[j],arr[low]
        count[1]+=1

        quick_sort(arr,low,j-1,count)
        quick_sort(arr,j+1,high,count)

n=int(input("Enter the length of array:"))
arr=[]
for k in range(n):
    s=int(input("Enter element:"))
    arr.append(s)
count=[0,0]
quick_sort(arr, 0, n-1, count)
print("Sorted array: ",arr)
print("No. of partitions: ",count[0])
print("No. of partitions: ",count[1])