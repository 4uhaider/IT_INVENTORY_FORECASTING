"""
Configuration file for the project
"""

# Paths
DATA_DIR = 'data'
OUTPUT_DIR = 'outputs'
MODELS_DIR = 'data/models'

# Data generation
N_MONTHS = 24

# Model training
TEST_SIZE = 0.2
RANDOM_STATE = 42

# Forecasting
FORECAST_HORIZON = 6

# Device configurations
DEVICES = {
    'Laptops': {'price': 800, 'reorder_level': 20},
    'Desktop_PCs': {'price': 600, 'reorder_level': 12},
    'Servers': {'price': 5000, 'reorder_level': 5},
    'Routers': {'price': 300, 'reorder_level': 3},
    'Switches': {'price': 250, 'reorder_level': 6},
    'Access_Points': {'price': 150, 'reorder_level': 8}
}