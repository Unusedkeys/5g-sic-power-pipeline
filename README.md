# 5G RAN Power Device Testing & Failure Analysis Pipeline

## Overview
This Python-based pipeline simulates the automated testing and monitoring of Silicon Carbide (SiC) power modules used in 5G Base Stations (gNodeB). It bridges component-level hardware characterization with macro-level telecom network monitoring.

## Features
1. **Synthetic Telemetry Generation:** Simulates 1 week of high-voltage SiC module test data, correlating Drain Current and Temperature with cyclical 5G network data loads.
2. **Automated Device Benchmarking:** Calculates theoretical conduction power loss and thermal maximums to evaluate device reliability under stress.
3. **Network Alarm Logic:** Parses time-series data to detect thermal runaway events (>150°C) and automatically generates simulated telecom network alarms for traffic rerouting.
4. **Visual Diagnostics:** Uses Matplotlib to plot multi-axis telemetry data for rapid Root Cause Analysis (RCA).

## Tech Stack
* **Language:** Python 3
* **Data Processing:** Pandas, NumPy
* **Visualization:** Matplotlib

## Use Cases
* **Test Engineering:** Automating the parsing of massive lab datasets (oscilloscopes/thermal chambers) to identify device failure states.
* **Telecom Operations:** Monitoring RAN hardware KPIs to prevent cell tower downtime and optimize network traffic distribution.