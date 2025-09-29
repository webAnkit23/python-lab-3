
# decimal to binary
num = int(input("Enter a decimal number: "))
if num==0:
    print("Binary: 0")
else:
    binary = []
    n = num
    while n > 0:
        binary.append(n%2)
        n = n//2
        print("Binary: ",end="")
        for bit in binary[ : :-1]:   
            print(bit,end="")
        print()