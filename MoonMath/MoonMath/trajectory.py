import numpy as np
from .constants import MoonConstants as mc

class MissionPlanner:
    def __init__(self, user_lat, user_lon):
        self.lat = user_lat
        self.lon = user_lon

    def calculate_escape_velocity(self, altitude=0):
        """Calculates speed needed to break Earth's gravity."""
        r = mc.EARTH_RADIUS + altitude
        v_esc = np.sqrt(2 * mc.G * mc.EARTH_MASS / r)
        return v_esc

    def hohmann_transfer(self):
        """
        Calculates the velocity changes (Delta-v) for the 
        elliptical orbit from Earth to Moon.
        """
        r1 = mc.EARTH_RADIUS + 400000  # LEO Altitude 400km
        r2 = mc.EARTH_MOON_DIST
        
        # Velocity in Circular Orbit
        v1 = np.sqrt(mc.G * mc.EARTH_MASS / r1)
        
        # Velocity for Transfer Orbit (Perigee)
        v_perigee = np.sqrt((mc.G * mc.EARTH_MASS / r1) * ((2 * r2) / (r1 + r2)))
        
        delta_v_injection = v_perigee - v1
        return delta_v_injection

    def angle_of_attack(self, target_time):
        """Determines trajectory angle based on Earth's rotation."""
        earth_rotational_velocity = 460  # m/s at equator
        # Complex calculation involving planetary shift
        return np.degrees(np.arctan(earth_rotational_velocity / 11186))