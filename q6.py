# Section 3 — Data Structures (10 Marks) 
# Q6. List & Tuple Operations: (4 Marks)
# • Create a list of 8 city names 
# • Print first 4 cities 
# • Print last 4 cities
# • Add a new city at end
# • Remove the first city 
# • Convert list to tuple and print

City = ["Bhopal","Indoor","Mumbai","Pune","Banglore","Hydrabad","Chennai","Ahemdabad"]
print(City[:4])
print(City[-4:])
City.append("Delhi")
print(City)
City.pop(0)
print(City)
City = tuple(City)
print(City)