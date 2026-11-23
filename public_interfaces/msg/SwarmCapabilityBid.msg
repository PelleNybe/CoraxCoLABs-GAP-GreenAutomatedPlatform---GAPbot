# SwarmCapabilityBid.msg
# Decentralized Consensus-Based Bundle Algorithm (CBBA) capability bid
# broadcast over the B.A.T.M.A.N.-adv Layer-2 mesh (bat0).

std_msgs/Header header

# Unique node identifier (e.g., "gapbot_01", "gapcrawler_01", "gapdrone_01", "gappod_01")
string node_id

# Unit type ("GAPbot", "GAPcrawler", "GAPdrone", "GAPpod")
string unit_type

# Target mission/task identifier
string task_id

# Operational domain tag (e.g., "c_ied", "forestry", "hazmat", "sar", "industry")
string domain

# Normalized CBBA capability match score [0.0, 1.0]
float32 capability_score

# Remaining battery State of Health / Charge [0.0, 100.0]
float32 battery_soc_pct

# Estimated time to reach task coordinates (seconds)
float32 estimated_eta_sec

# True if unit is currently available to accept bundle assignment
bool available
