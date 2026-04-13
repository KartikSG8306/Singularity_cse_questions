import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Interperting the values like satallite spinnig faster than orbit
k = 0.1                 
omega_orb = 1.0         
omega = 2.0             

dt = 0.01               
time = 0
max_time = 70

time_list = []
omega_list = []

while time < max_time:
    domega_dt = -k * (omega - omega_orb)
    omega = omega + domega_dt * dt

    time_list.append(time)
    omega_list.append(omega)

    time += dt

df = pd.DataFrame({
    "Time": time_list,
    "Angular Velocity": omega_list
})
plt.figure()
plt.plot(df["Time"], df["Angular Velocity"], label="ω (spin)")
plt.axhline(y=omega_orb, linestyle='--', label="ω_orb (locked state)")

plt.xlabel("Time")
plt.ylabel("Angular Velocity")
plt.title("Tidal Locking Simulation")
plt.legend()
plt.grid()

plt.show()