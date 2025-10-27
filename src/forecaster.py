import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

class InventoryForecaster:
    """
    Handles forecasting logic
    """
    
    def __init__(self, models, data):
        self.models = models
        self.data = data
        
    def forecast_device(self, device_type, months_ahead=6):
        """
        Forecast for a specific device
        """
        if device_type not in self.models:
            print(f"❌ No model found for {device_type}")
            return None
            
        model_info = self.models[device_type]
        model = model_info['model']
        last_data = model_info['last_data']
        features = model_info['features']
        
        forecasts = []
        current = last_data.copy()
        
        for i in range(months_ahead):
            # Update time features
            current_month = (current['month'] % 12) + 1
            current_quarter = (current_month - 1) // 3 + 1
            current_day = (current['day_of_year'] + 30) % 365
            is_year_end = 1 if current_month in [11, 12] else 0
            
            # Prepare features
            X_future = pd.DataFrame([{
                'month': current_month,
                'quarter': current_quarter,
                'is_year_end': is_year_end,
                'day_of_year': current_day,
                'stock_level': current['stock_level'],
                'lead_time_days': current['lead_time_days'],
                'demand_lag_1': current['demand'],
                'demand_lag_2': current.get('demand_lag_1', current['demand']),
                'demand_lag_3': current.get('demand_lag_2', current['demand']),
                'demand_ma_3': current.get('demand_ma_3', current['demand']),
                'demand_ma_6': current.get('demand_ma_6', current['demand']),
                'demand_std_3': current.get('demand_std_3', 2),
                'stock_demand_ratio': current['stock_demand_ratio']
            }])[features]
            
            # Predict
            pred = model.predict(X_future)[0]
            pred = max(1, int(round(pred)))
            
            forecasts.append({
                'month_ahead': i + 1,
                'predicted_demand': pred,
                'lower_bound': int(pred * 0.85),
                'upper_bound': int(pred * 1.15)
            })
            
            # Update for next iteration
            current['demand'] = pred
            current['month'] = current_month
            
        return pd.DataFrame(forecasts)
    
    def forecast_all_devices(self, months_ahead=6):
        """
        Forecast for all devices
        """
        all_forecasts = {}
        
        for device in self.models.keys():
            forecast = self.forecast_device(device, months_ahead)
            all_forecasts[device] = forecast
            
        return all_forecasts
    
    def visualize_forecasts(self, save_path=None):
        """
        Visualize forecasts for all devices
        """
        forecasts = self.forecast_all_devices(months_ahead=6)
        
        fig, axes = plt.subplots(2, 3, figsize=(18, 10))
        axes = axes.flatten()
        
        for idx, (device, forecast) in enumerate(forecasts.items()):
            ax = axes[idx]
            
            x = forecast['month_ahead']
            ax.plot(x, forecast['predicted_demand'], marker='o', 
                   linewidth=2, label='Forecast', color='blue')
            ax.fill_between(x, forecast['lower_bound'], forecast['upper_bound'],
                           alpha=0.3, color='blue')
            
            ax.set_title(f'{device} Forecast', fontweight='bold')
            ax.set_xlabel('Months Ahead')
            ax.set_ylabel('Demand')
            ax.legend()
            ax.grid(True, alpha=0.3)
            
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"🔮 Forecasts saved to: {save_path}")
            
        plt.close()