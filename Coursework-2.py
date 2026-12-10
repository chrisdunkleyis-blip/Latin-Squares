
#Investigating proportion of givens compared to solutions.

import Coursework_Fns as cw
import matplotlib.pyplot as plt
import time as tm
import math as mt
import copy



total_times = []
success_rate = []
r=1
complete_square = cw.solve_initialised(copy.deepcopy(cw.square))
for k in range(11):
    
    times = []
    p = k/10
    successes = 0
    
    for i in range(50):
        print(str(r), "/", 11*50)
        r += 1
        square = cw.remove_prop(complete_square, p)
        
        start = tm.perf_counter()
        result = cw.solve_initialised(square)
        end = tm.perf_counter()

        if result is not None:
            
            successes += 1
            times.append(end - start)
    success_rate.append((successes / 50) * 100)
    if sum(times) != 0:       
        total_times.append(sum(times)/len(times))
    else:
        total_times.append(float("nan"))
    


p_values = [k/10 for k in range(11)]

fig, ax1 = plt.subplots()


ax1.bar(p_values, total_times, width=0.06, label="Mean Solving Time")
ax1.set_xlabel("Proportion of Givens")
ax1.set_ylabel("Mean Solving Time (seconds)")
ax1.set_xticks(p_values)

ax2 = ax1.twinx()
ax2.plot(p_values, success_rate, marker="o",color="red", label="Success Rate")
ax2.set_ylabel("Success Rate (%)")
ax2.set_ylim(0, 100)

plt.title("Solving Time and Success Rate for Latin Squares of order-15")

bars, labels1 = ax1.get_legend_handles_labels()
lines, labels2 = ax2.get_legend_handles_labels()
ax1.legend(bars + lines, labels1 + labels2, loc="best")

plt.show()
