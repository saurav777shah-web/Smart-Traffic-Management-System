# Shared configuration constants for Smart Traffic Management Simulation System

# Display & Simulation Loop
WINDOW_WIDTH = 1000
WINDOW_HEIGHT = 700
FPS = 60
DT = 1.0 / FPS

# 4-Way Intersection & Road Geometry (1000x700 space)
JUNCTION_X_MIN = 440
JUNCTION_X_MAX = 560
JUNCTION_Y_MIN = 290
JUNCTION_Y_MAX = 410
LANE_WIDTH = 40
STOP_LINE_OFFSET = 15

# Zebra Crossings: (x, y, width, height)
CROSSWALKS = {
    "north": (440, 260, 120, 25),
    "south": (440, 415, 120, 25),
    "west": (410, 290, 25, 120),
    "east": (565, 290, 25, 120),
}

# Traffic Signal Phase Durations (seconds)
PHASE_NS_GREEN = 20.0
PHASE_NS_YELLOW = 3.0
PHASE_ALL_RED = 2.0
PHASE_EW_GREEN = 20.0
PHASE_EW_YELLOW = 3.0

# Pedestrian Clearance Extension
PEDESTRIAN_WALK_SPEED = 1.2
PEDESTRIAN_BUFFER_SEC = 1.5

# Vehicle Tiers: (width_px, height_px, max_speed, accel, braking, fine_multiplier)
VEHICLE_TIERS = {
    "light": {
        "types": ["Motorbike", "Scooter"],
        "width": 12,
        "height": 24,
        "max_speed": 15.0,
        "accel": 3.5,
        "braking": 6.0,
        "fine_multiplier": 1.0,
    },
    "medium": {
        "types": ["Car", "Taxi", "Sedan"],
        "width": 20,
        "height": 44,
        "max_speed": 12.0,
        "accel": 2.0,
        "braking": 4.5,
        "fine_multiplier": 1.5,
    },
    "heavy": {
        "types": ["Truck", "Bus", "Cargo"],
        "width": 26,
        "height": 70,
        "max_speed": 8.0,
        "accel": 1.0,
        "braking": 3.0,
        "fine_multiplier": 2.5,
    },
}

# Car-Following Safe Distance Constants
MIN_STANDSTILL_GAP = 15.0
REACTION_TIME_SEC = 0.5

# Virtual Speed Radar & Fine Enforcement
RADAR_TRIPWIRE_DIST = 120.0
SPEED_LIMIT = 12.0
BASE_FINE = 500.0
FINE_PER_EXCESS_SPEED = 50.0
VIOLATIONS_CSV_PATH = "data/violations.csv"

# Colors (RGB)
COLOR_BG = (30, 32, 36)
COLOR_ROAD = (55, 58, 64)
COLOR_CROSSWALK = (235, 235, 235)
COLOR_LIGHT_TIER = (46, 204, 113)
COLOR_MEDIUM_TIER = (52, 152, 219)
COLOR_HEAVY_TIER = (155, 89, 182)
COLOR_RED = (231, 76, 60)
COLOR_YELLOW = (241, 196, 15)
COLOR_GREEN = (46, 204, 113)
COLOR_WHITE = (245, 245, 245)