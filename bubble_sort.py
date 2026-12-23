def bubble_sort(arr):
    if len(arr)<=1:
        return arr
    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
n=int(input("Enter the length of array:"))
arr=[]
for k in range(n):
    s=int(input("Enter element:"))
    arr.append(s)
arr=bubble_sort(arr)
print("Sorted array: ",arr)


