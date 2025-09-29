
#Longest common prefix
s1 = input("Enter sting 1: ")
s2 = input("Enter string 2: ")
n = min(len(s1),len(s2))
lcp=""
for i in range(n):
    if s1[i]==s2[i]:
        lcp+=s1[i];
    else:
        break
    
if lcp:
    print("Longest common prefix: ",lcp)
else:
    print("No common prefix: ")