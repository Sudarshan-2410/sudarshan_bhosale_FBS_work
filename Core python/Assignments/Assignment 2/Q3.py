#  convert distant given in feet and inches into meter and centimeter.

# Input distance in feet and inches
feet = int(input("Enter feet: "))
inches = int(input("Enter inches: "))

# Convert total distance to meters
total_meters = (feet * 0.3048) + (inches * 0.0254)

# Separate into meters and centimeters
meters = int(total_meters)
centimeters = (total_meters - meters) * 100

print("Distance:")
print("Meters:", meters)
print("Centimeters:", centimeters)