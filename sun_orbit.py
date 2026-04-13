import numpy as np
import matplotlib.pyplot as plt
from galpy.orbit import Orbit
from galpy.potential import MWPotential2014

def plot_sun_orbit():
    sun_orbit = Orbit()

    t = np.linspace(0, 50, 1000)

    sun_orbit.integrate(t, MWPotential2014)

    x = sun_orbit.x(t)
    y = sun_orbit.y(t)

    plt.figure(figsize=(8, 8))
    plt.plot(x, y, color='orange', linewidth=1.5, label="Sun Orbit")

    plt.scatter(0, 0, color='black', marker='*', s=150, label='Galactic Center')

    plt.title("Sun's Orbit Around the Milky Way")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.legend()

    plt.axis('equal')  
    plt.show()

if __name__ == "__main__":
    plot_sun_orbit()