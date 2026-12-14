#1. Sum and Average of List
list=[5,10,15]
sum=0
for i in list:
  sum+=i
print("Sum is ",sum)
avg=sum/len(list)
print("Average is ",avg)

#2. Max and Min in List
list=[12,7,22,3]
max=list[0]
min=list[0]
for i in list:
  if i>max:
    max=i
  if i<min:
    min=i
print("Max is ",max)
print("Min is ",min)

#3. Reverse a List
li=[1,2,3,4]
print("Reversed List ",li[::-1])

#4. Second Largest Element
list=[5,10,20,15]
lar=0
sec_lar=0
for i in list:
  if i>lar:
    sec_lar=lar
    lar=i
  elif i>sec_lar and i!=lar:
    sec_lar=i
if sec_lar==0:
  print("No second largest element")
else:
  print("Second largest = ",sec_lar)

#5. Merge Two Lists
list1=[1,2]
list2=[3,4]
merge_list=list1+list2
print("Merged List ",merge_list)