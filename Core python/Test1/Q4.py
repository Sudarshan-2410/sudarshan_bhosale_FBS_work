
def painting_cost(area, interior_cost, exterior_cost):
    interior_total = area * interior_cost
    exterior_total = area * exterior_cost
    total_cost = interior_total + exterior_total

    return interior_total, exterior_total, total_cost


area = int(input("Enter area of one wall: "))
interior_cost = int(input("Enter interior painting cost per sq unit: "))
exterior_cost = int(input("Enter exterior painting cost per sq unit: "))

interior, exterior, total = painting_cost(area, interior_cost, exterior_cost)

print("Interior painting cost =", interior)
print("Exterior painting cost =", exterior)
print("Total painting cost =", total)