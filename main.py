# %%

import random
import numpy as np
import matplotlib.pyplot as plt

# Stage 1: Create empty lists
cpu_readings = []
ram_readings = []
disk_readings = []

# Stage 2: Generate 10 random readings
for i in range(10):
    cpu_usage = random.randint(0, 100)
    ram_usage = random.randint(0, 100)
    disk_usage = random.randint(0, 100)

    cpu_readings.append(cpu_usage)
    ram_readings.append(ram_usage)
    disk_readings.append(disk_usage)

# Stage 3: Convert lists into NumPy arrays
cpu_array = np.array(cpu_readings)
ram_array = np.array(ram_readings)
disk_array = np.array(disk_readings)

# Stage 4: Performance Analysis
print("\n========== PERFORMANCE ANALYSIS ==========")

print("\nCPU PERFORMANCE")
print("Average:", round(np.mean(cpu_array), 2), "%")
print("Maximum:", np.max(cpu_array), "%")
print("Minimum:", np.min(cpu_array), "%")

print("\nRAM PERFORMANCE")
print("Average:", round(np.mean(ram_array), 2), "%")
print("Maximum:", np.max(ram_array), "%")
print("Minimum:", np.min(ram_array), "%")

print("\nDISK PERFORMANCE")
print("Average:", round(np.mean(disk_array), 2), "%")
print("Maximum:", np.max(disk_array), "%")
print("Minimum:", np.min(disk_array), "%")


# Stage 5: Alert Function
def check_alerts(resource, usage, threshold):
    if usage > threshold:
        print("WARNING:", resource, "usage is HIGH:", usage, "%")
    else:
        print("NORMAL:", resource, "usage is:", usage, "%")


# Check all readings
print("\n========== SYSTEM ALERTS ==========")

for i in range(10):
    print("\nReading", i + 1)

    check_alerts("CPU", cpu_readings[i], 80)
    check_alerts("RAM", ram_readings[i], 80)
    check_alerts("DISK", disk_readings[i], 80)


# Stage 6: Data Visualization using Matplotlib

readings = range(1, 11)

# CPU Usage Graph
plt.figure(figsize=(8, 5))
plt.plot(readings, cpu_readings, marker='o', label='CPU Usage')
plt.title("CPU Usage Over 10 Readings")
plt.xlabel("Reading Number")
plt.ylabel("Usage (%)")
plt.ylim(0, 100)
plt.xticks(range(1, 11))
plt.grid(True)
plt.legend()
plt.show()


# RAM Usage Graph
plt.figure(figsize=(8, 5))
plt.plot(readings, ram_readings, marker='o', label='RAM Usage')
plt.title("RAM Usage Over 10 Readings")
plt.xlabel("Reading Number")
plt.ylabel("Usage (%)")
plt.ylim(0, 100)
plt.xticks(range(1, 11))
plt.grid(True)
plt.legend()
plt.show()


# Disk Usage Graph
plt.figure(figsize=(8, 5))
plt.plot(readings, disk_readings, marker='o', label='Disk Usage')
plt.title("Disk Usage Over 10 Readings")
plt.xlabel("Reading Number")
plt.ylabel("Usage (%)")
plt.ylim(0, 100)
plt.xticks(range(1, 11))
plt.grid(True)
plt.legend()
plt.show()


# %%


# %%



