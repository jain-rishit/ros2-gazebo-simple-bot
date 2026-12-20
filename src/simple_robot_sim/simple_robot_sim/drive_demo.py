"""Drive a slow circle after Gazebo starts publishing odometry."""
import signal
import time

import rclpy
from geometry_msgs.msg import Twist
from nav_msgs.msg import Odometry
from rclpy.executors import ExternalShutdownException
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.signals import SignalHandlerOptions


class CircleDriver(Node):
    def __init__(self):
        super().__init__('circle_driver')
        self.declare_parameter('linear_speed', 0.25)
        self.declare_parameter('angular_speed', 0.22)
        self.declare_parameter('duration', 0.0)
        self.publisher = self.create_publisher(Twist, 'cmd_vel', 10)
        self.subscription = self.create_subscription(
            Odometry, 'odom', self.on_odometry, qos_profile_sensor_data)
        self.started_at = None
        self.last_odometry = None
        self.finished = False
        self.timer = self.create_timer(0.05, self.tick)
        self.get_logger().info('Waiting for Gazebo odometry before moving.')

    def on_odometry(self, _message):
        self.last_odometry = time.monotonic()
        if self.started_at is None:
            self.started_at = self.get_clock().now()
            self.get_logger().info('Driving a slow circle. Stop the launch to stop the demo.')

    def tick(self):
        command = Twist()
        if self.started_at is not None and not self.finished:
            elapsed = (self.get_clock().now() - self.started_at).nanoseconds / 1e9
            duration = float(self.get_parameter('duration').value)
            if duration > 0.0 and elapsed >= duration:
                self.finished = True
                self.get_logger().info('Demo duration reached; robot stopped.')
            elif self.last_odometry is not None and time.monotonic() - self.last_odometry < 1.0:
                command.linear.x = float(self.get_parameter('linear_speed').value)
                command.angular.z = float(self.get_parameter('angular_speed').value)
        self.publisher.publish(command)


def main(args=None):
    rclpy.init(args=args, signal_handler_options=SignalHandlerOptions.NO)
    node = CircleDriver()
    stopping = False

    def request_stop(_signum, _frame):
        nonlocal stopping
        stopping = True

    signal.signal(signal.SIGINT, request_stop)
    signal.signal(signal.SIGTERM, request_stop)
    try:
        while rclpy.ok() and not stopping:
            rclpy.spin_once(node, timeout_sec=0.1)
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        if rclpy.ok():
            for _ in range(3):
                node.publisher.publish(Twist())
                time.sleep(0.03)
        node.destroy_node()
        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
