"""
Report Generator Module
Creates summary reports
"""

def generate_report(data, models, forecasts, output_dir='outputs'):
    """
    Generate HTML report
    """
    
    html = """
    <html>
    <head>
        <title>Inventory Forecast Report</title>
        <style>
            body { font-family: Arial; margin: 40px; }
            h1 { color: #2c3e50; }
            table { border-collapse: collapse; width: 100%; margin: 20px 0; }
            th, td { border: 1px solid #ddd; padding: 12px; text-align: left; }
            th { background-color: #3498db; color: white; }
            .good { color: green; font-weight: bold; }
            .warning { color: orange; font-weight: bold; }
        </style>
    </head>
    <body>
        <h1>🖥️ IT Inventory Forecast Report</h1>
        <p>Generated: """ + str(data['date'].max()) + """</p>
        
        <h2>📊 Summary</h2>
        <table>
            <tr>
                <th>Device</th>
                <th>Avg Demand</th>
                <th>Next Month Forecast</th>
                <th>Status</th>
            </tr>
    """
    
    for device in data['device_type'].unique():
        device_data = data[data['device_type'] == device]
        avg_demand = device_data['demand'].mean()
        next_month = forecasts[device].iloc[0]['predicted_demand']
        status = '<span class="good">✅ Good</span>' if avg_demand < 20 else '<span class="warning">⚠️ Check</span>'
        
        html += f"""
            <tr>
                <td>{device}</td>
                <td>{avg_demand:.1f}</td>
                <td>{next_month}</td>
                <td>{status}</td>
            </tr>
        """
    
    html += """
        </table>
    </body>
    </html>
    """
    
    report_path = f'{output_dir}/inventory_report.html'
    with open(report_path, 'w') as f:
        f.write(html)
    
    print(f"📄 Report saved to: {report_path}")