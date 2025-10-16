import time
timestamp = time.strftime('%H:%M:%S')
if (timestamp <= time.strftime('10:00:00')):
    print("GoodMoring",timestamp)
elif(timestamp <= time.strftime('17:00:00') ):
    print("GoodAfterNoon",timestamp)
elif(timestamp <= time.strftime('21:00:00') ):
    print("GoodEvening",timestamp)
elif(timestamp <= time.strftime('23:00:00') ):
    print("Goodnight",timestamp)


# timestamp = time.strftime('%M')
# print(timestamp)

# timestamp = time.strftime('%S')
# print(timestamp)