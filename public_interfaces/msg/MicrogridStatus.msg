# MicrogridStatus.msg
# Off-grid base station telemetry published by GAPpod (2.4 kW solar,
# 15 kWh LiFePO4 buffer, 6-slot <45s swap carousel, 1.2 kW inductive pad).

std_msgs/Header header

# Instantaneous dual-axis solar array generation (Watts)
float32 solar_power_w

# 15 kWh LiFePO4 buffer State of Charge [0.0, 100.0]
float32 lifepo4_soc_pct

# Number of 100% charged battery cartridges ready in the 6-slot carousel [0..6]
uint8 available_charged_packs

# Active wireless inductive charging power on the Aerial Bay (Watts)
float32 aerial_pad_charging_w

# Measured sustained wind speed from ultrasonic anemometer (m/s)
float32 wind_speed_ms

# True when wind >= 14.0 m/s or precipitation triggers UAV flight safety interlock
bool flight_interlock_active
