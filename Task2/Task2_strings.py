#6. Count Vowels, Consonants, Digits, Spaces
str="Java 8 is cool"
Vowels=0
Consonants = 0
Digits = 0
Spaces = 0
vowel_set = "aeiouAEIOU"
for ch in str:
    if ch in vowel_set:
        Vowels += 1
    elif ch.isspace():
        Spaces += 1
    elif ch.isdigit():
        Digits += 1
    elif ch.isalpha():
        Consonants += 1
print("Vowels = ",Vowels)
print("Consonants = ",Consonants)
print("Digits = ",Digits)
print("Spaces = ",Spaces)

#7. String Palindrome Checker
string1="madam"
string2=string1[::-1]
if string1==string2:
  print("Palindrome")
else:
  print("Not Palindrome")

#8. Character Frequency
freq={}
s="hello"
for char in s:
  freq[char]=freq.get(char,0)+1
print(freq)

#9. Anagram Checker
st1="silent"
st2="listen"
if (sorted(st1)==sorted(st2)):
  print("Anagrams")
else:
  print("Not Anagrams")