#6. List Example
a="A B C"
list1=a.split()
print('  '.join(list1))

#7. Sort List Using sorted()
list2=[4,1,2,3]
print(sorted(list2))

#8. Word Frequency using Dictionary
def char_freq(s):
  freq={}
  for word in s.lower().split():
    freq[word]=freq.get(word,0)+1
  return freq
print(char_freq("Python is fun and Python is powerful"))

#9. Remove Duplicates using Set
list3=[2,3,2,4,3]
print(list(set(list3)))