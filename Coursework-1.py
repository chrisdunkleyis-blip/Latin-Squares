import Coursework_Fns as cw
import matplotlib.pyplot as plt
import time as tm
import math as mt
import copy



#Mean time to solve a matrix using randomness 
times = []
for k in range(10):  
     
    start = tm.perf_counter()
    square = cw.solve_randomly(cw.square)
    end = tm.perf_counter()
    elapsed = end - start
    times.append(elapsed)
cw.print_square(square)
print("Mean seconds for this random solve is: ", mt.fsum(times) / len(times))




#Mean time to solve a matrix using swapping techniques
times = []
for k in range(1000):
    start = tm.perf_counter()
    square = cw.solve_initialised(cw.square)
    end = tm.perf_counter()
    elapsed = end - start
    times.append(elapsed)
cw.print_square(square)

print("Mean seconds for this swapped solve is: ", mt.fsum(times) / len(times))



mean_times_previously_recorded_swapped = {"5": 0.0008608, "9": 0.02784, "10": 0.04516}
# mean_times_previously_recorded_random = {"5": 1.7481, "9": 8.6976, "10": 32.4081}
plt.bar(mean_times_previously_recorded_swapped.keys(), mean_times_previously_recorded_swapped.values())
# plt.bar(mean_times_previously_recorded_random.keys(), mean_times_previously_recorded_random.values())
plt.title("Order of matrix vs Time to solve using swapping method")
plt.xlabel("Order")
plt.ylabel("Time")
plt.show()


