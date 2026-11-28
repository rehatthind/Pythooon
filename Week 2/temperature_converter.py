def temperature_converter(): 
    user_input = input("Enter temperature (e.g., F51, C11):").strip()

    if len(user_input) < 2:
        print("Invalid input. Please enter a valid temperature with valid 'C' or 'F' prefix")
        return
    
    prefix = user_input[0].upper()

    try:
        temperature = float(user_input[1:])
    except ValueError:
        print("Invalid input. Please enter a valid temperature with valid 'C' or 'F' prefix")
        return

    # F to C
    if prefix == "F":
        celsius = (temperature - 32) * 5 / 9
        print(f"{user_input[0].upper()}{temperature:g} degrees Farenheit is converted to {celsius:.2f} degrees Celsius")

    elif prefix == "C":
        farenheit = (temperature * 9/5) + 32
        print(f"{user_input[0].upper()}{temperature:g} degrees Celsius is converted to {farenheit:.2f} degrees Farenheit")

    else :
        print("Invalid input. Please enter a valid temperature with valid 'C' or 'F' prefix")

temperature_converter()