import pandas as pd
import numpy as np
from datetime import datetime, timedelta

# Device configurations
DEVICE_CONFIG = {
    'Laptops': {
        'base_demand': 15,
        'price': 800,
        'seasonality': 0.3,
        'growth_rate': 0.25
    },
    'Desktop_PCs': {
        'base_demand': 8,
        'price': 600,
        'seasonality': 0.2,
        'growth_rate': 0.15
    },
    'Servers': {
        'base_demand': 3,
        'price': 5000,
        'seasonality': 0.1,
        'growth_rate': 0.3
    },
    'Routers': {
        'base_demand': 2,
        'price': 300,
        'seasonality': 0.05,
        'growth_rate': 0.1
    },
    'Switches': {
        'base_demand': 4,
        'price': 250,
        'seasonality': 0.15,
        'growth_rate': 0.2
    },
    'Access_Points': {
        'base_demand': 5,
        'price': 150,
        'seasonality': 0.2,
        'growth_rate': 0.2
    }
}

def generate_inventory_data(n_months=24, save_path=None):
    """
    Generate realistic IT inventory data
    
    Args:
        n_months (int): Number of months of historical data
        save_path (str): Path to save CSV file
    
    Returns:
        pd.DataFrame: Generated inventory data
    """
    
    # Generate date range
    start_date = datetime.now() - timedelta(days=30*n_months)
    dates = [start_date + timedelta(days=30*i) for i in range(n_months)]
    
    data = []
    
    for device_name, config in DEVICE_CONFIG.items():
        for i, date in enumerate(dates):
            month = date.month
            
            # Seasonal pattern (sine wave)
            seasonal_factor = 1 + config['seasonality'] * np.sin(2 * np.pi * (month - 1) / 12)
            
            # Growth trend
            trend_factor = 1 + (i / n_months) * config['growth_rate']
            
            # Random noise (±15%)
            noise_factor = np.random.uniform(0.85, 1.15)
            
            # Calculate demand
            demand = int(config['base_demand'] * seasonal_factor * trend_factor * noise_factor)
            demand = max(1, demand)
            
            # Stock level (1.2-1.8x demand)
            stock = int(demand * np.random.uniform(1.2, 1.8))
            
            # Lead time (supplier delivery time)
            lead_time = np.random.randint(7, 30)
            
            # Build record
            data.append({
                'date': date,
                'device_type': device_name,
                'demand': demand,
                'stock_level': stock,
                'lead_time_days': lead_time,
                'price_per_unit': config['price'],
                'month': month,
                'quarter': (month - 1) // 3 + 1,
                'is_year_end': 1 if month in [11, 12] else 0,
                'day_of_year': date.timetuple().tm_yday,
                'year': date.year
            })
    
    df = pd.DataFrame(data)
    df['total_value'] = df['stock_level'] * df['price_per_unit']
    
    if save_path:
        df.to_csv(save_path, index=False)
        print(f"💾 Data saved to: {save_path}")
    
    return df