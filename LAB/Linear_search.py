arr=[10,25,30, 45, 50]
target=int(input("Enter the element to search: "))
found=-1
for i in range(len(arr)):
    if arr[i]==target:
        found=1
        break
if found==1:
    print("Element found")
else:
    print("Element not found")
