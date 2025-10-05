def hotalcost(knights):
    return 140*knights
def planeride(city):
    if "india" == city:
        return 220
    elif "ajman" == city:
        return 222
    elif "los" == city:
        return 404
def rentalcar(days):
    if days >= 7:
        return 70*days
    elif days >= 3:
        return 30*days
    else:
        return 20*days
print("carcost: ",rentalcar(5))
print("cost of planeride: ",planeride("los"))
print("hotalcost: ",hotalcost(10))