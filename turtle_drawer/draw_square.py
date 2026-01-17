#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
import turtle
class  TurtleDrawer(Node):
    def __init__(self):
        super().__init__('turtle_drawer')
        self.get_logger().info('Drawing square with turtle!')
        t = turtle.Turtle()
        t.color("blue")
        for _ in range(4):
            t.forward(100)
            t.right(90)
        turtle.done()
def main(args=None):
    rclpy.init(args=args)
    node= TurtleDrawer()
    rclpy.spin(node)
    rclpy.shutdown()
if __name__ == '__main__':
    main()
