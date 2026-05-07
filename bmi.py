

def calculate_bmi(height, weight):
    print("Height = " + str(height))
    print("Weight = " + str(weight))
    bmi = weight / (height ** 2)
    print(f"BMI = {bmi:.2f}")
    if bmi < 18.5:
        print(-1)
    elif bmi < 25.0:
        print(0)
    else:
        print(1)
    return bmi

calculate_bmi(weight=57, height=1.73)
