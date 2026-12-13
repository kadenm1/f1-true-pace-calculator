print("----------------------------------------------")
print("Welcome To Kadens True Pace F1 Calculator")
print("----------------------------------------------\n")

print("""Note The following Calculations aren't 100% due 
to the formula being linear and not taking account for uncertainties \n""")

print("Answer is given as if the car had 0kg fuel\n")

print("Lets calculate the True Pace of the car during a specific lap: \n")

newRun = input("""\nWould you like to make a new calculation? 
Your previous calculation was stored in the History of the Calculator(y/n): """)

newRun = newRun.lower()

record = []

calculation = 0

while newRun == "y":
    def data_req_to_find_true_pace():
        try:
            rawLapTime = float(input("\nEnter the Raw lap time in seconds: "))
            massstart = float(
                input("\nEnter the mass of fuel at the start of the race in kg: ")
            )
            massend = float(
                input("\nEnter the mass of fuel at the end of the race in kg: ")
            )
            numOfLaps = int(input("\nEnter the number of total laps in the race: "))
            n = int(input("\nEnter the number of the selected lap: "))
        except ValueError:
            print("invalid data, Please enter a numeric value")
            exit()
        data_collection = {
            "Raw lap time": rawLapTime,
            "Mass start": massstart,
            "Mass end": massend,
            "Number of laps": numOfLaps,
            "Number of selected laps": n,
        }
        if rawLapTime <= 0:
            print("\n\nThe lap time cannot be less than 0")
            exit()
        if massstart <= 0 or massend < 0:
            print(
                "\n\nThe mass cannot be less than 0 at the start of the race and the mass at the end cannot be less than 0"
            )
            exit()

        if numOfLaps <= 0:
            print("\n\nThe number of laps cannot be less than 0")
            exit()
        if n <= 0 or n == 0:
            print("\n\nThe number of selected laps cannot be less than 0")
            exit()
        if numOfLaps < n:
            print(
                "\n\nThe number of selected laps cannot be greater than the number of laps in total"
            )
            exit()
        else:
            print(
                "\nThank you for entering valid data, please wait whilst we calculate the true pace"
            )

        return data_collection


    data_collection = data_req_to_find_true_pace()


    def true_pace_f1_calc():
        circuitFuelweightSens = 0.035
        rawLapTime = data_collection.get("Raw lap time")
        massstart = data_collection.get("Mass start")
        massend = data_collection.get("Mass end")
        numOfLaps = data_collection.get("Number of laps")
        n = data_collection.get("Number of selected laps")
        truePace = rawLapTime - ((massstart - ((massstart - massend) / numOfLaps) * (
                    n - 1)) * circuitFuelweightSens)

        return truePace


    truePace = true_pace_f1_calc()
    print(f"The true pace of the car during that lap is: {truePace:,.2f}", "seconds")

    calculation += 1

    record.append({
        "Calculation":calculation,
        "Raw lap time": data_collection.get("Raw lap time"),
        "Number of laps": data_collection.get("Number of laps"),
        "Number of selected laps": data_collection.get("Number of selected laps"),
        "True pace": (f"{truePace:,.2f}")
    })

    for entry in record:
        print("\n",entry)

    newRun = input(
        "\nWould you like to make a new calculation? Your previous calculation was stored in the History of the Calculator(y/n): "
    )

    newRun = newRun.lower()

if newRun == "n":
    print("\nThank you, see you soon!")
    exit()