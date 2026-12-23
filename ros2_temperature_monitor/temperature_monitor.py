#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 Hikaru Sawaya
# SPDX-License-Identifier: BSD-3-Clause

import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32, String


def judge_temperature(temperature):
    if temperature < 30:
        return '正常'
    elif temperature < 40:
        return '注意'
    else:
        return '危険'


class TemperatureMonitor(Node):

    def __init__(self):
        super().__init__('temperature_monitor')

        self.subscription = self.create_subscription(
            Float32,
            'temperature',
            self.temperature_callback,
            10
        )

        self.publisher = self.create_publisher(
            String,
            'temperature_status',
            10
        )

        self.get_logger().info('温度異常判定を開始しました')

    def temperature_callback(self, msg):
        temperature = msg.data

        status = judge_temperature(temperature)

        result = String()
        result.data = status

        self.publisher.publish(result)

        self.get_logger().info(
            f'温度: {temperature:.1f} ℃ 判定: {status}'
        )


def main(args=None):
    rclpy.init(args=args)
    node = TemperatureMonitor()

    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()
