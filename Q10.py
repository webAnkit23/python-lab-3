
substances = {
    "Water":100,
    "Mercury":357,
    "Copper":1187,
    "Silver":2167,
    "Gold":660
}
observed = float(input("Enter the observed boiling point: "))
found = False
for substance,bp in substances.items():
    lower_limit = bp*0.95
    upper_limit = bp*1.05
    if(lower_limit <= observed <= upper_limit):
        print("Substance identified: ",substance)
        found = True
        break
if not found:
    print("Substance not identified ")