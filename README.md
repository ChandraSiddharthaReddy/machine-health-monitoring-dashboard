# Machine Health Monitoring Dashboard

A local Streamlit dashboard for viewing machine sensor trends and summary statistics.

## Run
```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

Optional CSV: `machine_sensor_data.csv`. Include numeric sensor columns such as `temperature_c`, `vibration_mm_s`, `pressure_bar`, and `rotational_speed_rpm`. A timestamp column is optional. If no CSV exists, the dashboard displays generated demo readings.

This is a visualization prototype, not an automated fault diagnosis or safety system.
