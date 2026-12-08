#!/usr/bin/env python3
"""
swarm_communicator.py

A synthetic ROS 2 node demonstrating how the 4-unit GAP swarm (GAPbot,
GAPcrawler, GAPdrone, and GAPpod) communicates over a kernel-level
B.A.T.M.A.N.-adv Layer-2 mesh network (bat0) secured with NIST FIPS 203/204 PQC.

Author: Pelle Nyberg, Corax CoLAB (https://coraxcolab.com)
"""

import json
import random

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


class SwarmCommunicatorNode(Node):
    def __init__(self):
        super().__init__('swarm_communicator_node')

        # --- Subscriptions across the 4-unit GAP Swarm ---
        self.drone_odom_sub = self.create_subscription(
            String,
            '/gapdrone_1/fmu/out/vehicle_odometry',
            self.drone_odom_callback,
            10,
        )
        self.bot_odom_sub = self.create_subscription(
            String,
            '/gapbot_1/fmu/out/vehicle_odometry',
            self.bot_odom_callback,
            10,
        )
        self.crawler_odom_sub = self.create_subscription(
            String,
            '/gapcrawler_1/fmu/out/vehicle_odometry',
            self.crawler_odom_callback,
            10,
        )
        self.pod_status_sub = self.create_subscription(
            String,
            '/gappod_1/microgrid/status',
            self.pod_status_callback,
            10,
        )

        # --- Publishers (Swarm Coordination) ---
        self.mission_status_pub = self.create_publisher(
            String,
            '/gap_swarm/mission_status',
            10,
        )

        timer_period = 2.0  # seconds
        self.timer = self.create_timer(timer_period, self.broadcast_status)

        self.agent_id = "gapbot_1"
        self.get_logger().info(
            f"{self.agent_id} Swarm Communicator Initialized on bat0 (4-unit mesh)..."
        )

    def drone_odom_callback(self, msg):
        """Callback for when we receive odometry from a GAPdrone."""
        self.get_logger().info(f"[{self.agent_id}] Received GAPdrone telemetry: '{msg.data}'")

    def bot_odom_callback(self, msg):
        """Callback for when we receive odometry from another GAPbot."""
        self.get_logger().debug(f"[{self.agent_id}] Received sibling GAPbot telemetry: '{msg.data}'")

    def crawler_odom_callback(self, msg):
        """Callback for when we receive telemetry from a GAPcrawler."""
        self.get_logger().info(f"[{self.agent_id}] Received GAPcrawler telemetry: '{msg.data}'")

    def pod_status_callback(self, msg):
        """Callback for when we receive microgrid/swap status from GAPpod."""
        self.get_logger().info(f"[{self.agent_id}] Received GAPpod microgrid status: '{msg.data}'")

    def broadcast_status(self):
        """Periodically broadcast mission status to the decentralized bat0 mesh."""
        status_payload = {
            "agent_id": self.agent_id,
            "mesh_interface": "bat0",
            "pqc_suite": "NIST-FIPS-203-204",
            "timestamp": self.get_clock().now().nanoseconds,
            "current_task": "scout_sector_alpha",
            "battery_percent": round(random.uniform(40.0, 99.0), 1),
            "ai_insights": {
                "anomalies_detected": random.randint(0, 3),
                "confidence": round(random.uniform(0.7, 0.99), 2),
            },
            "mesh_signal_strength": "optimal",
        }

        msg = String()
        msg.data = json.dumps(status_payload)
        self.mission_status_pub.publish(msg)
        self.get_logger().info(
            f"[{self.agent_id}] Broadcasting status to swarm: {status_payload['current_task']}"
        )


def main(args=None):
    rclpy.init(args=args)
    node = SwarmCommunicatorNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
