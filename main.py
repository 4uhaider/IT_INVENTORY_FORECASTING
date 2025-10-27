import sys
from src.data_generator import generate_inventory_data
from src.data_analyzer import InventoryAnalyzer
from src.model_trainer import ModelTrainer
from src.forecaster import InventoryForecaster
from src.report_generator import generate_report

def main():
    """
    Main execution function
    """
    print("="*70)
    print("🖥️  IT INVENTORY FORECASTING SYSTEM")
    print("="*70)
    
    # Configuration
    CONFIG = {
        'n_months': 24,
        'forecast_horizon': 6,
        'test_size': 0.2,
        'output_dir': 'outputs',
        'data_dir': 'data'
    }
    
    try:
        # Step 1: Generate/Load Data
        print("\n[1/5] 📊 Generating inventory data...")
        data = generate_inventory_data(
            n_months=CONFIG['n_months'],
            save_path=f"{CONFIG['data_dir']}/inventory_data.csv"
        )
        print(f"✅ Generated {len(data)} records")
        
        # Step 2: Analyze Data
        print("\n[2/5] 📈 Analyzing data...")
        analyzer = InventoryAnalyzer(data)
        analyzer.explore_data()
        analyzer.visualize_trends(save_path=f"{CONFIG['output_dir']}/trends.png")
        print("✅ Analysis complete")
        
        # Step 3: Train Models
        print("\n[3/5] 🤖 Training models...")
        trainer = ModelTrainer(data)
        models = trainer.train_all_models(test_size=CONFIG['test_size'])
        trainer.save_models(f"{CONFIG['data_dir']}/models")
        print("✅ All models trained")
        
        # Step 4: Generate Forecasts
        print("\n[4/5] 🔮 Generating forecasts...")
        forecaster = InventoryForecaster(models, data)
        forecasts = forecaster.forecast_all_devices(
            months_ahead=CONFIG['forecast_horizon']
        )
        forecaster.visualize_forecasts(save_path=f"{CONFIG['output_dir']}/forecasts.png")
        print("✅ Forecasts generated")
        
        # Step 5: Generate Report
        print("\n[5/5] 📄 Generating report...")
        generate_report(data, models, forecasts, output_dir=CONFIG['output_dir'])
        print("✅ Report saved")
        
        print("\n" + "="*70)
        print("✅ PROJECT COMPLETE!")
        print("="*70)
        print(f"\n📁 Check '{CONFIG['output_dir']}' folder for results")
        print("\nGenerated files:")
        print("  - inventory_data.csv")
        print("  - trends.png")
        print("  - forecasts.png")
        print("  - inventory_report.html")
        
    except Exception as e:
        print(f"\n❌ Error: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)

if __name__ == "__main__":
    main()