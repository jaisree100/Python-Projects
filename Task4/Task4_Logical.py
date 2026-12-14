#10. Armstrong Number Check
num=153
sum=0
temp=num
while temp>0:
  digit=temp%10
  sum+=digit**3
  temp//=10
if num==sum:
  print("Armstrong Number")
else:
  print("Not Armstrong Number")

s = "{[()()]}"
st = []
for c in s:
    if c in "({[":
        st.append(c)
    elif c in ")}]":
        if (
            not st
            or (c == ")" and st[-1] != "(")
            or (c == "}" and st[-1] != "{")
            or (c == "]" and st[-1] != "[")
        ):
            print("Not Balanced")
            break
        st.pop()
else:
    print("Balanced" if not st else "Not Balanced")

#12.Binary Search
list1=[1,3,5,7,9]
key=5
def binary_search(list1,key):
  left=0
  n=len(list1)
  right=n-1
  while left<=right:
    mid=(left+right)//2
    if list1[mid]==key:
      return mid
    elif list1[mid]<key:
      left=mid+1
    else:
      right=mid-1
  return -1
result=binary_search(list1,key)
if result!=-1:
  print("Element found at index ",result)
else:
  print("Element not found")

#13. Bubble Sort
list2=[5,1,4,2]
for i in range(len(list2)-1):
  for j in range(len(list2)-i-1):
    if list2[j]>list2[j+1]:
      list2[j],list2[j+1]=list2[j+1],list2[j]
print(list2)