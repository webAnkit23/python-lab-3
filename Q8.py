
#Octagon password
blood_group = input("Enter your blood group: ")
month = input("Enter your birth month: ")
day = input("Enter your birth date: ")
mobile = input("Enter your mobile no: ")
part1 = blood_group[0].upper()
part2 = month[:3].lower()
part3 = day
part4 = mobile[-3:]
final_code = part1 + part2 + part3 + part4
print("Generated password: ",final_code)