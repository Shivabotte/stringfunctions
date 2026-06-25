# find the length of string
s='hello good morning'
print(len(s))
# print first of character of string
s='hello good morning'
print(s[0])
#Print the last character of a string
s='hello good morning'
print(s[-1])
#Convert a string to uppercase.
s='hello good morning'
print(s.upper())
#Convert a string to lowercase.
s='hello good morning'
print(s.lower())
#Reverse a string.
s='hello good morning'
print(s[::-1])
#Check whether a string is a palindrome.
s='madam'
h=s[::-1]
if s==h:
    print("palindrom")
else:
    print("not a palindrome")
#Count the number of vowels in a string.
s='hello good morning'
v='aeiouAEIOU'
count=0
for i in s:
    if i in v:
        count+=1
print(count)
#Count the number of consonants in a string
s='hello good morning'
v='aeiouAEIOU'
count=0
for i in s:
    if i not in v and i.isalpha():
        count+=1
print(count)
# Count the occurrence of a given character in a string
s='hello good morning'
print(s.count('l'))
#Remove all spaces from a string.
s='hello good morning'
print(s.replace(" ",""))
#Replace all occurrences of a character with another character.
s='hello good morning'
print(s.replace("o","0"))
#Check whether a string starts with a given substring.
s='hello good morning'
print(s.startswith("he"))
#Find the index of the first occurrence of a character.
s='hello good morning'
print(s.find('e'))
#Extract the first 3 characters of a string.
s='hello good morning'
print(s[:3])
#Extract the last 4 characters of a string.
s='hello good morning'
print(s[-4:])

#Count the number of words in a sentence.
s='hello good morning'
c=0
for i in s:
    if i==" ":
        c+=1
print(c+1)
#Convert a sentence into a list of words.
s='hello good morning'
print(s.split())
#Join a list of words into a single string.
words = ["hello", "world",'beautiful']
print(" ".join(words))
#Remove leading and trailing spaces from a string.
s='   hello good morning   '
print(s.strip())
# Count the number of uppercase letters in a string.
s='hEllo good mOrninG'
c=0
for i in s:
    if i.isupper():
        c+=1
print(c)
# Count the number of lowercase letters in a string.
s='hEllo good mOrninG'
c=0
for i in s:
    if i.islower():
        c+=1
print(c)
#Check whether a string contains only digits.
s='hE1lo good m0rninG'
print(s.isdigit())
# Check whether a string contains only alphabets.
s='hEllogoodmorninG'
print(s.isalpha())
# Check whether a string contains only alphanumeric characters.
s='hE1logoodm0rninG'
print(s.isalnum())
# Capitalize the first letter of a string.
s='hello good morning'
print(s.capitalize())
#Capitalize the first letter of every word in a sentence.
s='hello good morning'
print(s.title())
# Swap uppercase letters to lowercase and vice versa.
s='hello good morning'
print(s.swapcase())
#Remove duplicate characters from a string.
from collections import Counter
s='hello good morning'
print(Counter(s))
print(Counter(s))
# Remove duplicate characters from a string.
s='hello good morning'
res=""
for i in s:
    if i not in res:
        res+=i
print(res)
# Find the most frequent character in a string.
s='hello good morning'
freq={}
for i in s:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
max_char=max(freq,key=freq.get)
print(max_char)
# Find the first non-repeating character in a string.
s='hello good morning'
freq={}
for i in s:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
for i in s:
    if freq[i]==1:
        print(i)
        break
#Find the second most frequent character in a string.
s='hello good morning'
freq={}
for i in s:
    if i in freq:
        freq[i]+=1
    else:
        freq[i]=1
for i in s:
    if freq[i]==2:
        print(i)
        break
#Check whether two strings are anagrams.
print(sorted("listen") == sorted("silent"))
#Find the longest word in a sentence.
s='hello good morning'
words=s.split()
print(max(words,key=len))
# Find the shortest word in a sentence.
s='hello good morning'
words=s.split()
print(min(words,key=len))
# Remove all vowels from a string.
s = 'hello good morning'
v = 'aeiouAEIOU'
for i in v:
    s = s.replace(i, " ")
print(s)
# Generate all possible substrings of a string.
s = 'hello'
sub=[]
for i in range(len(s)):
    for j in range(i+1,len(s)+1):
        sub.append(s[i:j])
print(sub)
#Find the length of the longest substring without repeating characters.
s = "abcabcbb"
seen = {}
start = max_len = 0

for i, ch in enumerate(s):
    if ch in seen and seen[ch] >= start:
        start = seen[ch] + 1
    seen[ch] = i
    max_len = max(max_len, i - start + 1)

print(max_len)
#Compress a string (aaabbcc → a3b2c2).
