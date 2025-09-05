miles_per_gallon = float(input())

if miles_per_gallon <= 0:
    print("Error: Miles per gallon must be greater than zero.")
    exit()

dollars_per_gallon = float(input())
miles_driven = float(input())

def driving_cost(miles_per_gallon, dollars_per_gallon, miles_driven):
    gallons_used = miles_driven / miles_per_gallon
    total_cost = gallons_used * dollars_per_gallon
    return total_cost


miles_list = [10, 50, 400]

for i in range(3):
    total_cost = driving_cost(miles_per_gallon, dollars_per_gallon, miles_list[i])
    print(f"Cost of driving {miles_list[i]} miles: ${total_cost:.2f}")


    # gas_cost = (miles_driven / miles_per_gallon) * dollars_per_gallon
    # may be more coherent math 

