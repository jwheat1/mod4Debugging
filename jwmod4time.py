# program that asks for current time 
# how many hours do they want to wait
# what time will it be after they wait X hours





currentTimeStr = input("What is the current time (in hours 0-23)? ")
waitTimeStr = input("How many hours do you want to wait ") # missing closing parenthesis

currentTimeInt = int(currentTimeStr) # naming mismatch
waitTimeInt = int(waitTimeStr) 

finalTimeInt = currentTimeInt + waitTimeInt
print("The final time will be:", finalTimeInt) # added the output message 
