def statement_generator(statement, decoration):
    """Decorates statements, one line only"""
    print(f"\n{decoration * 5} {statement} {decoration * 5}")


# Displays instructions
def instructions():
    """Displays instructions on request"""
    statement_generator("Instructions", "-")

    print('''
1. Input your starting unit (from unit)
2. Input the amount of your from unit
3. Input unit you want it to be converted to (to unit)
4. Type 'xxx' to end program
    ''')


# *** Main Routine Starts here *****
weight_dict = {
    "kilograms":  1,
    "kg": 1,
    "grams": 1000,
    "g": 1000,
    "tons": 0.001,
    "tonnes": 0.001,
    "t": 0.001,
    "milligrams": 1000000,
    "mg": 1000000
}


time_dict = {
    "milliseconds": 60000,
    "ms": 60000,
    "millisecond": 60000,
    "seconds": 60,
    "sec": 60,
    "s": 60,
    "second": 60,
    "minute": 1,
    "minutes": 1,
    "min": 1,
    "hour": 0.0166667,
    "hours": 0.0166667,
    "hr": 0.0166667,
    "h": 0.0166667,
}

distance_dict = {
    "millimetres": 1000,
    "millimetre": 1000,
    "millimeter": 1000,
    "millimeters": 1000,
    "mm": 1000,
    "centimetres": 100,
    "centimetre": 100,
    "centimeters": 100,
    "centimeter": 100,
    "cm": 100,
    "mimimeters": 38,
    "mmm": 38,
    "mimters": 12,
    "mim": 12,
    "metres": 1,
    "metre": 1,
    "meters": 1,
    "meter": 1,
    "m": 1,
    "kilometres": 0.001,
    "kilometre": 0.001,
    "kilometers": 0.001,
    "kilometer": 0.001,
    "km": 0.001
}

# Combines dictionaries to check whether they entered a valid measurement
unit_types = distance_dict | time_dict | weight_dict

# Asks if user wants to display instructions
want_instructions = input("Press <enter> to see instructions "
                          "or any key to continue: ")
if want_instructions == "":
    instructions()

# Finds the units you want to convert and the amount
conversion_loop = ""
while conversion_loop == "":

    from_unit = input("From unit > ")
    while True:
        try:
            amount = float(input("Amount > "))
            if amount <= 0:
                print(">:(")
            else:
                break

        except ValueError:
                print("Input valid number")

    to_unit = input("To unit > ")


    # Multiplies to get standard value
    multiply_by = unit_types[to_unit]
    standard = amount * multiply_by

    # Divides to get desired value
    divide_by = unit_types[from_unit]
    answer = standard / divide_by

    print(f"There are {answer} {to_unit} in {amount} {from_unit}\n")

    conversion_loop = input("Press enter to run the code again or 'xxx' to end the program: ")

print("\nThank you for using the conversion calculator")