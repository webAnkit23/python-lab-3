
acc = int(input("Enter account no: "))
code = input("Enter use code(R/C/I): ")
units = int(input("Enter killowatt hr used: "))
bill = 0
if code=="R":
    bill = 6 + 0.052*units
elif code == "C":
    if units<=1000:
        bill = 60
    else:
        bill = 60 + (units-1000)*0.045
elif code=="I":
    t = input("Enter time (P=peak),(O=off peak)")
    if t=="P":
        if units<=1000:
            bill = 76
        else:
            bill = 76 + (units - 1000)*0.065
    elif t=="O":
        if units<=1000:
            bill = 40
        else:
            bill = 40 + (units - 1000)*0.028
    else:
        print("Invalid code: ")
print("Account: ",acc)
print("Bill: $",bill)