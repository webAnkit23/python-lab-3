
n = input("Enter your roll no: ")
if(n[0]=="1"):
    print(n[0] + ":" + "UG")
elif(n[0]=="2"):
     print(n[0] + ":" + "PG")
else:
     print(n[0] + ":" + "Research: ")
if(n[1:3]=="01"):
    print(n[1:3] + ":" + "Civil Engineering ")
elif(n[1:3]=="02"):
    print(n[1:3] + ":" + "Mechanical Department ")
elif(n[1:3]=="03"):
    print(n[1:3] + ":" + "Production Engineering: ")
elif(n[1:3]=="04"):
    print(n[1:3] + ":" + "Computer Science: ")
elif(n[1:3]=="05"):
    print(n[1:3] + ":" + "Computer Applications: ")
print(n[3] + ":" + "MCA")
print(n[4:6] + ":" + "Year of joining ")
print(n[6:9] + ":" + "Roll Number ") 