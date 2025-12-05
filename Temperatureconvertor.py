unit = input ("Enter the unit of the temperture ('C' for Celcius / 'F' for fahrenheit): ").lower()
temp = float (input("Enter the temperature here: "))

if unit == "c":
    temp = round((temp*9) /5 + 32 , 1)
    print(f"The temperature is {temp}°F")
elif unit == "f":
    temp = (temp - 32*5) / 9
    print(f"The temperature is {temp}°C")
else:
    print(f"{unit} is not a valid unit!")