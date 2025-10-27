import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

class InventoryAnalyzer:
    """
    Handles data exploration and visualization
    """
    
    def __init__(self, data):
        self.data = data
        
    def explore_data(self):
        """
        Print basic data exploration
        """
        print("\n" + "="*70)
        print("📊 DATA EXPLORATION")
        print("="*70)
        
        print(f"\nDataset Shape: {self.data.shape}")
        print(f"\nDevice Types: {self.data['device_type'].unique().tolist()}")
        print(f"\nDate Range: {self.data['date'].min()} to {self.data['date'].max()}")
        
        print("\n📈 Summary Statistics:")
        print(self.data[['demand', 'stock_level', 'lead_time_days']].describe())
        
        print("\n📊 Average Demand by Device:")
        print(self.data.groupby('device_type')['demand'].mean().sort_values(ascending=False))
        
    def visualize_trends(self, save_path=None):
        """
        Create visualizations
        """
        fig, axes = plt.subplots(2, 2, figsize=(15, 10))
        
        # Plot 1: Demand over time
        for device in self.data['device_type'].unique():
            device_data = self.data[self.data['device_type'] == device]
            axes[0, 0].plot(device_data['date'], device_data['demand'], 
                           marker='o', label=device, linewidth=2)
        axes[0, 0].set_title('Demand Trends Over Time', fontsize=14, fontweight='bold')
        axes[0, 0].set_xlabel('Date')
        axes[0, 0].set_ylabel('Demand')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3)
        
        # Plot 2: Average demand by device
        avg_demand = self.data.groupby('device_type')['demand'].mean().sort_values()
        avg_demand.plot(kind='barh', ax=axes[0, 1], color='steelblue')
        axes[0, 1].set_title('Average Demand by Device', fontsize=14, fontweight='bold')
        axes[0, 1].set_xlabel('Average Demand')
        
        # Plot 3: Seasonal patterns
        monthly = self.data.groupby('month')['demand'].mean()
        axes[1, 0].plot(monthly.index, monthly.values, marker='o', 
                       linewidth=3, color='green', markersize=10)
        axes[1, 0].set_title('Seasonal Pattern', fontsize=14, fontweight='bold')
        axes[1, 0].set_xlabel('Month')
        axes[1, 0].set_ylabel('Average Demand')
        axes[1, 0].set_xticks(range(1, 13))
        axes[1, 0].grid(True, alpha=0.3)
        
        # Plot 4: Stock vs Demand
        axes[1, 1].scatter(self.data['demand'], self.data['stock_level'], 
                          alpha=0.5, color='coral')
        axes[1, 1].set_title('Stock vs Demand', fontsize=14, fontweight='bold')
        axes[1, 1].set_xlabel('Demand')
        axes[1, 1].set_ylabel('Stock Level')
        axes[1, 1].grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"📊 Visualization saved to: {save_path}")
        
        plt.close()