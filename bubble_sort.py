def bubble_sort(arr):
    if len(arr)<=1:
        return arr
    for i in range(len(arr)):
        for j in range(0,len(arr)-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr

def binary_search(arr,key):
    low=0
    high=len(arr)-1
    while low <=high:
        mid=(low+high)//2
        if arr[mid]==key:
            return mid
        elif arr[mid]<key:
            low=mid+1
        else:
            high=mid-1
    return -1
            
n=int(input("Enter the length of array:"))
arr=[]
for k in range(n):
    s=int(input("Enter element:"))
    arr.append(s)

is_sorted=False

while True:
    print("\n----MENU----")
    print("1.Bubble sort")
    print("2.Binary Search")
    print("3.Exit...")
    ch=int(input("Enter your choice: "))
    if ch==1:
        arr=bubble_sort(arr)
        is_sorted=True
        print("Sorted array: ",arr)
    elif ch==2:
        if not is_sorted:
            print("Array must be sorted first using bubble sort")
            arr=bubble_sort(arr)
            print("Sorted array: ",arr)
        key=int(input("Enter the element to search: "))
        result=binary_search(arr,key)
        if result!= -1:
            print("Element found at position: ",result)
        else:
            print("Element not found")
    elif ch==3:
        print("Exiting program")
        break
    else:
        print("Invalid choice")


