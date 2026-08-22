# Hybrid IoT Accident Reporting – Python Simulation Package

This package produces the main simulation behaviour used in the Node-RED prototype:

Accident Generator -> Severity Classification -> Network Status Check ->
GPRS Primary / Satellite Fallback -> Cloud Log -> Dashboard Event ->
Performance Metrics -> CSV Results

## Main features

- Accident event generation
- Vehicle ID, GPS latitude/longitude, speed and impact values
- Severity classification:
  - CRITICAL: speed >= 80 km/h AND impact >= 4 g
  - SERIOUS: speed >= 60 km/h OR impact >= 3 g
  - MINOR: otherwise
- GPRS as primary communication path
- Satellite as fallback path
- 5-second simulated satellite delay
- Simulated GPRS failures
- Delivery success/failure
- Incident Detection Time (IDT)
- Alert Transmission Delay (ATD)
- Dashboard Response Time (RT)
- Packet Delivery Ratio (PDR)
- Failover percentage
- Failover success rate
- Average latency by communication channel
- CSV event log and summary output

## Output

results
  event_results.csv
  summary_results.csv
  summary.json
  event_results.json