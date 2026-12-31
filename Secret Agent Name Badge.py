#=========================================
print("Secret Agent Name Badge Generator")
#=========================================

#Step 1
name= input("Enter your name:")
favourite_gadget= input("Enter you favourite gadget:")

#Step 2
agent_number=2650798
speed_rating=9.2
mission_count=219
height_m=2.16
active_status=True

#Step 3
print("\nName:", name, "     \nThe data type for this is ->",type(name))
print("\nFavourite Gadget:", favourite_gadget, "     \nThe data type for this is ->",type(favourite_gadget))
print("\nAgent Number:", agent_number, "     \nThe data type for this is ->",type(agent_number))
print("\nSpeed Rating:", speed_rating, "     \nThe data type for this is ->",type(speed_rating))
print("\nMission Count:", mission_count, "     \nThe data type for this is ->",type(mission_count))
print("\nHeight in metres:", height_m, "     \nThe data type for this is ->",type(height_m))
print("\nActive Status:", True, "     \nThe data type for this is ->",type(True))

#Step 4
AgentNumber=str(agent_number)
print("\n\nAgent Number:", AgentNumber, "     \nThe data type for this is now ->",type(AgentNumber))
SpeedRating=str(speed_rating)
print("\nSpeed Rating:", SpeedRating, "     \nThe data type for this is now ->",type(SpeedRating))
MissionCount=str(mission_count)
print("\nMission Count:", MissionCount, "     \nThe data type for this is now ->",type(MissionCount))
Heightm=str(height_m)
print("\nHeight in metres:", Heightm, "     \nThe data type for this is now ->",type(Heightm))
ActiveStatus=str(active_status)
print("\nActive Status:", ActiveStatus, "     \nThe data type for this is ->",type(ActiveStatus))




