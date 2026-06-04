import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_synthetic_lab_data(filename="sic_module_logs.csv"):
    print("Generating synthetic SiC telemetry data...")
    
    # 1. Setup: 1 week of data, logged every 5 minutes
    num_records = 7 * 24 * 12 
    start_time = datetime(2026, 6, 1, 0, 0, 0)
    timestamps = [start_time + timedelta(minutes=5*i) for i in range(num_records)]
    
    # 2. Baseline Network Traffic (5G Data Load in Gbps)
    # Simulates a daily cycle: low at night, high during the day
    time_of_day_effect = np.sin(np.linspace(0, 14 * np.pi, num_records)) 
    data_load = 5.0 + (time_of_day_effect * 3.0) + np.random.normal(0, 0.5, num_records)
    data_load = np.clip(data_load, 1.0, 10.0) # Keep realistic bounds
    
    # 3. Electrical Characteristics
    # Gate Voltage is normally stable around 15V
    gate_voltage = np.random.normal(15.0, 0.1, num_records)
    
    # Drain Current spikes with 5G data load
    drain_current = (data_load * 4.5) + np.random.normal(0, 1.0, num_records)
    
    # 4. Thermal Characteristics (The crucial part)
    # Base temp correlates with current, plus ambient weather (let's say 25C base)
    base_temp = 25.0 + (drain_current * 1.5)
    temperature = base_temp + np.random.normal(0, 2.0, num_records)
    
    # 5. Inject a Device Failure (Anomaly)
    # In the last 12 hours, the cooling fails and the device starts overheating
    anomaly_start = num_records - (12 * 12) 
    temperature[anomaly_start:] += np.linspace(0, 80, len(temperature[anomaly_start:]))
    drain_current[anomaly_start:] += np.linspace(0, 15, len(drain_current[anomaly_start:]))
    
    # 6. Package and Save
    df = pd.DataFrame({
        'timestamp': timestamps,
        '5g_data_load_gbps': np.round(data_load, 2),
        'gate_voltage_V': np.round(gate_voltage, 2),
        'drain_current_A': np.round(drain_current, 2),
        'temperature_C': np.round(temperature, 2)
    })
    
    df.to_csv(filename, index=False)
    print(f"Success! Generated {num_records} rows of data and saved to '{filename}'.")

if __name__ == "__main__":
    generate_synthetic_lab_data()