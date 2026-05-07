def display_main_menu():
    print("Enter some numbers separated by commas:(such as 5, 67, 32) ")

def get_user_input():
    print("print your input numbers:")
    user_input = input()
    x = user_input.split(",")
    list = [int(num) for num in x]
    return list

def calc_average_temperature(numbers):
    average = sum(numbers) / len(numbers)
    print("average =" + str(average))
    return average

def calc_min_max_temperature(numbers):
    mini = min(numbers)
    maxi = max(numbers)
    print("min =" + str(mini))
    print("max =" + str(maxi))
    return [mini,maxi]

def calc_median_temperature(num_list):
    orderlist = sorted(num_list)
    l = len(orderlist)
    if l%2 == 0:
        median = (orderlist[l//2] + orderlist[l//2 - 1]) /2
    else:
        median = orderlist[l//2]
    print("median =" + str(median))
    return median


def main():
    print("ET0735 (DevOps for AIoT) - Lab 2 - Introduction to Python")
    display_main_menu()
    num_list = get_user_input()
    print("your input are:" + str(num_list))
    calc_average_temperature(num_list)
    calc_min_max_temperature(num_list)
    calc_median_temperature(num_list)

if __name__ == "__main__":   
    main()