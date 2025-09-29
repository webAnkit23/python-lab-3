
#Anagrams
is_anagram = True
s1 = input("Enter string s1: ")
s2 = input("Enter string s2: ")
for x in s1:
    if x not in s2:
        is_anagram = False
        break;
if(len(s1)==len(s2) and is_anagram==True):
    print("Anagrams")
else:
    print("Not anagrams: ")