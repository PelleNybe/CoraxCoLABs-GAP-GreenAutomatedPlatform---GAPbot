# CiedDetection.msg
# NATO STANAG 4680 dual-sensor C-IED subsurface detection message
# published by GAPbot's SFCW GPR (0.5-4.0 GHz, 35 cm depth) + Pulse-Induction EMI head.

std_msgs/Header header

# Target classification (e.g., "PMN-2", "VS-50", "PFM-1", "minimum_metal_anomaly")
string ordnance_class

# Estimated burial depth in centimeters (up to 35.0 cm)
float32 depth_cm

# Fused GPR + EMI detection confidence [0.0, 1.0]
float32 confidence

# True when physical high-visibility token was dropped via mine_marker_link
bool physical_marker_dropped

# Sub-centimeter RTK-GPS / local SLAM coordinates of the hazard
geometry_msgs/Point32 hazard_coordinates

# NIST FIPS 204 (ML-DSA-65) signature digest for STANAG 2982 / UNMAS IMSMA export
string pqc_signature_hex
