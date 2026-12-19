import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState

class LegJointPublisher(Node):
    def __init__(self):
        super().__init__('leg_joint_publisher')
        self.pub = self.create_publisher(JointState, 'joint_states', 10)
        self.t = 0.0
        self.timer = self.create_timer(0.02, self.publish_joints)  # 50 Hz

    def publish_joints(self):
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['hip_joint', 'knee_joint']

        # Simple walking-like hip swing + positive knee flexion
        hip_angle = 0.45 * math.sin(self.t)
        knee_angle = 0.55 * (0.5 + 0.5 * math.sin(self.t - 0.8))
        msg.position = [hip_angle, knee_angle]

        self.pub.publish(msg)
        self.t += 0.05

def main(args=None):
    rclpy.init(args=args)
    node = LegJointPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
