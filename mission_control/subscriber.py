import rclpy
from std_msgs.msg import String
from rclpy.node import Node
class Subscriber(Node):
    def __init__(self):
        super().__init__('Message_subscriber')
        self.get_logger().info('Message subscriber node has been started.')
        self.subscription = self.create_subscription(String, 'mission_command', self.listener_callback, 10)
    def listener_callback(self, msg):
        self.get_logger().info('Received message: "%s"' % msg.data)


def main(args=None):
    rclpy.init(args=args)
    node = Subscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()