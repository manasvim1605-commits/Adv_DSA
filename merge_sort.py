def merge_sort(arr,count):
    if len(arr)<=1:
        return arr
    count[0]+=1

    mid=len(arr)//2
    left=arr[:mid]
    right= arr[mid:]
    
    left=merge_sort(left,count)
    right=merge_sort(right,count)
    return merge(left,right,count)

def merge(left,right,count):
    i=0
    j=0
    result=[]
    while i <len (left) and j <len(right):
        count[1]+=1
        if left[i]<right[j]:
            result.append(left[i])
            i +=1
        else:
            result.append(right[j])
            j+=1
    while i<len(left):
        result.append(left[i])
        i+=1
    while j<len(right):
        result.append(right[j])
        j+=1
    return result

count=[0,0]
n=int(input("Enter the length of array:"))
arr=[]
for k in range(n):
    s=int(input("Enter element:"))
    arr.append(s)
arr=merge_sort(arr,count)
print("Sorted array: ",arr)
print("No. of partitions: ",count[0])
print("No. of partitions: ",count[1])