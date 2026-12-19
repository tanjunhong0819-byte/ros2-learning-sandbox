import math
from collections import deque
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu

class ImuMonitor(Node):
    def __init__(self):
        super().__init__('imu_monitor')
        self.sub = self.create_subscription(Imu, 'imu/data', self.callback, 10)
        self.az_window = deque(maxlen=20)  # 0.2 s moving average at 100 Hz
        self.count = 0
        self.get_logger().info('Monitoring /imu/data with moving-average filter...')

    def callback(self, msg):
        raw_az = msg.linear_acceleration.z
        self.az_window.append(raw_az)
        smooth_az = sum(self.az_window) / len(self.az_window)

        # Recover yaw/tilt angle from quaternion (qz, qw)
        angle_rad = 2.0 * math.atan2(msg.orientation.y, msg.orientation.w)
        angle_deg = math.degrees(angle_rad)

        self.count += 1
        # Print a clean status update every 0.5 s (50 samples)
        if self.count % 50 == 0:
            self.get_logger().info(
                f'raw_az={raw_az:5.2f} | smooth_az={smooth_az:5.2f} | tilt={angle_deg:6.1f} deg'
            )

        # Simple threshold-based motion event detection
        if smooth_az > 10.6:
            self.get_logger().warn(f'STEP / BUMP detected! (smooth_az={smooth_az:.2f})')
        if abs(angle_deg) > 40.0 and self.count % 25 == 0:
            self.get_logger().warn(f'HIGH TILT detected! ({angle_deg:.1f} deg)')

def main(args=None):
    rclpy.init(args=args)
    node = ImuMonitor()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
