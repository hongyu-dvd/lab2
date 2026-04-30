

def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    bmi = weight / (height ** 2)
    print(f"BMI = {bmi:.2f}")
    if bmi < 18.5:
        print("too skinny")
    elif bmi < 25.0:
        print("normal")
    else:
        print("too fat")
    return bmi

calculate_bmi(weight=57, height=1.73)
