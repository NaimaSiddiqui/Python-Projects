import time
start_time,end_time=0,0
def start():
 global start_time
 start_time=time.time()

def stop():
 global end_time,start_time
 end_time= time.time()
 elapsed_time = end_time - start_time
 print(f"Stat time:{start_time} End time: {end_time},Elapsed time: {elapsed_time} seconds")

while True:
 command=input("Enter start/stop:")
 if command=="start":
  start()
 elif command=="stop":
  stop() 