import numpy as np

class MoonConstants:
    # Physical Constants
    G = 6.67430e-11  # Gravitational Constant
    EARTH_MASS = 5.972e24  # kg
    MOON_MASS = 7.347e22   # kg
    EARTH_RADIUS = 6371000  # meters
    MOON_RADIUS = 1737000   # meters
    
    # Distance (Average)
    EARTH_MOON_DIST = 384400000  # meters
    
    # Atmospheric/Environmental
    SEA_LEVEL_PRESSURE = 101325  # Pa
    VACUUM_PRESSURE = 0.0
    SOLAR_RADIATION_FLUX = 1361  # W/m^2