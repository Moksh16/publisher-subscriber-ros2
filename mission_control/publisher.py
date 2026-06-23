from std_msgs.msg import String
import rclpy
from rclpy.node import Node

class MyNode(Node):
    def __init__(self):
        super().__init__('Mission_commander')
        self.get_logger().info('Mission commander node has been started.')
        self.publisher_ = self.create_publisher(String, 'mission_command', 10)
        self.timer = self.create_timer(1.0, self.publish_message)
        self.counter = 0

    def publish_message(self):
        msg = String()
        msg.data = 'Current mission: searching.'
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.counter += 1


def main(args=None):
    rclpy.init(args=args)
    node = MyNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()