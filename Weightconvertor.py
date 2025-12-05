weight = float (input("Eneter the weight here: "))
unit = input ("Enter the unit here (K/L): ").lower()

if unit == "k":
    result = weight*2.205
    unit = "Lbs."
elif unit == "l":
    result = weight/2.205
    unit = "Kgs."
else:
    print(f"{unit} is not a valid unit!")

print(f"Your weight is {round(result , 1)} {unit}")