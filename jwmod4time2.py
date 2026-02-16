# alarm clock program 
# what time is it 
# how many hours to wait before alarm will sound






str_time = input("What time is it now?")
str_wait_time = input("What is the number of hours to wait?") # spelling mistake nours
time = int(str_time)
wait_time = int(str_wait_time)  # name error wai_time

time_when_alarm_go_off = time + wait_time  
print(time_when_alarm_go_off)
