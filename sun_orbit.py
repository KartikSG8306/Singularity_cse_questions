import numpy as np
import matplotlib.pyplot as plt
from galpy.orbit import Orbit
from galpy.potential import MWPotential2014

def plot_sun_orbit():
    # Define Sun-like orbit (normalized units)
    sun_orbit = Orbit()

    # Time array (dimensionless for galpy)
    t = np.linspace(0, 50, 1000)

    # Integrate orbit
    sun_orbit.integrate(t, MWPotential2014)

    # Extract coordinates
    x = sun_orbit.x(t)
    y = sun_orbit.y(t)

    # Plot
    plt.figure(figsize=(8, 8))
    plt.plot(x, y, color='orange', linewidth=1.5, label="Sun Orbit")

    # Galactic center
    plt.scatter(0, 0, color='black', marker='*', s=150, label='Galactic Center')

    plt.title("Sun's Orbit Around the Milky Way")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.grid(True)
    plt.legend()

    plt.axis('equal')  # IMPORTANT for circular shape
    plt.show()

if __name__ == "__main__":
    plot_sun_orbit()