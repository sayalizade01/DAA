n=int(input("Enter number of element:"))
arr=[]
for i in range(n):
    x=int(input("Enter the element :"))
    arr.append(x)
key=int(input("Enter the element to search:"))
low=0
high=n-1
while low<=high:
    mid=(low+high)//2
    if arr[mid]==key:
        print("Element found at index:",mid)
        break
    elif arr[mid]<key:
        low=mid+1
    else:
        high=mid-1
else:
    print("Element not found in the array.")