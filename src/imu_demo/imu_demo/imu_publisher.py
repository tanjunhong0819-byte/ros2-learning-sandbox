import math
import random
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Imu
from geometry_msgs.msg import TransformStamped
from tf2_ros import TransformBroadcaster

class ImuPublisher(Node):
    def __init__(self):
        super().__init__('imu_publisher')
        self.publisher_ = self.create_publisher(Imu, 'imu/data', 10)
        self.tf_broadcaster = TransformBroadcaster(self)
        self.t = 0.0
        self.timer = self.create_timer(0.01, self.publish_imu)  # 100 Hz

    def publish_imu(self):
        now = self.get_clock().now().to_msg()
        # Smooth tilting angle (radians)
        angle = 0.8 * math.sin(self.t)
        self.t += 0.03

        qz = math.sin(angle / 2.0)
        qw = math.cos(angle / 2.0)

        # Fake vertical accel with Gaussian noise + periodic "step" bumps
        bump = 2.5 if math.sin(self.t * 2.0) > 0.95 else 0.0
        az = 9.81 + bump + random.gauss(0.0, 0.3)

        msg = Imu()
        msg.header.stamp = now
        msg.header.frame_id = 'imu_link'
        msg.orientation.z = qz
        msg.orientation.w = qw
        msg.linear_acceleration.z = az
        self.publisher_.publish(msg)

        tf = TransformStamped()
        tf.header.stamp = now
        tf.header.frame_id = 'world'
        tf.child_frame_id = 'imu_link'
        tf.transform.translation.z = 0.5
        tf.transform.rotation.z = qz
        tf.transform.rotation.w = qw
        self.tf_broadcaster.sendTransform(tf)

def main(args=None):
    rclpy.init(args=args)
    node = ImuPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
