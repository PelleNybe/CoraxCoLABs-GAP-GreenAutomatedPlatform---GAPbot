# HazmatTelemetry.msg
# 10 Hz multi-gas profiling and Ultrasonic Pulse-Echo NDT telemetry
# published by GAPcrawler's GasDetectionEngine and UltrasonicNDTEngine.

std_msgs/Header header

# Methane concentration (% Lower Explosive Limit)
float32 ch4_lel_pct

# Carbon Monoxide concentration (ppm)
float32 co_ppm

# Hydrogen Sulfide concentration (ppm, IDLH monitoring)
float32 h2s_ppm

# Ambient Oxygen percentage (%)
float32 o2_pct

# Measured structural wall thickness from Hilbert A-scan NDT (mm)
float32 ndt_wall_thickness_mm

# True if internal crack or delamination anomaly is detected
bool ndt_anomaly_detected

# Spatial coordinates of the measurement
geometry_msgs/Point32 position
