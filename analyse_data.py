import pandas as pd
import matplotlib.pyplot as plt

def analyze_sic_performance(filename="sic_module_logs.csv"):
    print(f"Loading telemetry data from {filename}...")
    
    # Brute-force data ingestion
    df = pd.read_csv(filename)
    
    # ---------------------------------------------------------
    # 1. MICROCHIP FOCUS: Device Characterization & Benchmarking
    # ---------------------------------------------------------
    # Let's assume an R_DS(on) (On-Resistance) of 25 milliohms for this SiC MOSFET
    r_ds_on = 0.025 
    
    # Calculate conduction loss: P = I^2 * R
    df['power_loss_W'] = (df['drain_current_A'] ** 2) * r_ds_on
    
    max_temp = df['temperature_C'].max()
    avg_power_loss = df['power_loss_W'].mean()
    
    print("\n--- MICROCHIP: DEVICE DATASHEET SUMMARY ---")
    print(f"Max Operating Temperature observed: {max_temp}°C")
    print(f"Average Conduction Power Loss: {avg_power_loss:.2f} W")
    
    # ---------------------------------------------------------
    # 2. TELECOM FOCUS: Network Monitoring & Alarm Logic
    # ---------------------------------------------------------
    critical_temp_threshold = 150.0 # Celsius (typical failure point for standard packaging)
    
    print("\n--- TELECOM: RAN ALARM MONITORING ---")
    
    # Isolate all rows where the temperature crossed the critical threshold
    alarms = df[df['temperature_C'] > critical_temp_threshold]
    
    if not alarms.empty:
        # Grab the exact moment the failure started
        first_alarm = alarms.iloc[0]
        print(f"CRITICAL ALARM TRIGGERED at {first_alarm['timestamp']}")
        print(f"Root Cause: gNodeB Sector 3 Power Module Thermal Runaway.")
        print(f"Current Temperature: {first_alarm['temperature_C']}°C.")
        print("Action Required: Reroute cellular traffic to Sector 2 and dispatch field engineer.\n")
    else:
        print("Status: Normal. No thermal anomalies detected.\n")

    # ---------------------------------------------------------
    # 3. VISUALIZATION: The Troubleshooting Report
    # ---------------------------------------------------------
    print("Generating visual diagnostic report...")
    fig, ax1 = plt.subplots(figsize=(12, 6))

    # Plot the SiC Temperature on the primary Y-axis
    color = 'tab:red'
    ax1.set_xlabel('Time (Samples - 1 Week Duration)')
    ax1.set_ylabel('SiC Module Temperature (°C)', color=color, fontweight='bold')
    ax1.plot(df.index, df['temperature_C'], color=color, linewidth=2, label='SiC Temp')
    ax1.tick_params(axis='y', labelcolor=color)
    
    # Draw the failure threshold line
    ax1.axhline(y=critical_temp_threshold, color='black', linestyle='--', linewidth=2, label='Failure Threshold (150°C)')

    # Plot the 5G Network Load on a secondary Y-axis to show correlation
    ax2 = ax1.twinx()  
    color = 'tab:blue'
    ax2.set_ylabel('5G Data Load (Gbps)', color=color, fontweight='bold')  
    ax2.plot(df.index, df['5g_data_load_gbps'], color=color, alpha=0.3, label='5G Load')
    ax2.tick_params(axis='y', labelcolor=color)

    # Clean up the chart
    plt.title('Automated Root Cause Analysis: 5G RAN Power Module Failure', fontsize=14, fontweight='bold')
    fig.tight_layout()
    plt.show()

if __name__ == "__main__":
    analyze_sic_performance()