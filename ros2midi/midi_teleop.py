#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import rtmidi
import threading
import time


class MidiTeleopNode(Node):
    def __init__(self):
        super().__init__('midi_teleop')
        
        # Create publisher for cmd_vel
        self.cmd_vel_pub = self.create_publisher(Twist, 'cmd_vel', 10)
        
        # MIDI setup
        self.midiin = rtmidi.MidiIn()
        available_ports = self.midiin.get_ports()
        
        if available_ports:
            self.get_logger().info(f"Available MIDI ports: {available_ports}")
            # Use the first available port
            self.midiin.open_port(0)
            self.get_logger().info(f"Opened MIDI port: {available_ports[0]}")
        else:
            self.get_logger().warn("No MIDI input ports available! Creating virtual port.")
            self.midiin.open_virtual_port("ROS2 MIDI Input")
        
        # Set MIDI callback
        self.midiin.set_callback(self.midi_callback)
        
        # Current velocity command
        self.current_twist = Twist()
        
        # Movement parameters
        self.max_linear_speed = 1.0  # m/s
        self.max_angular_speed = 2.0  # rad/s
        
        # Key mapping (MIDI note numbers)
        self.key_mapping = {
            60: 'forward',    # C4
            62: 'backward',   # D4
            64: 'left',       # E4
            65: 'right',      # F4
            67: 'stop',       # G4
        }
        
        # Active keys tracking
        self.active_keys = set()
        
        # Create timer for publishing cmd_vel
        self.timer = self.create_timer(0.1, self.publish_cmd_vel)  # 10 Hz
        
        self.get_logger().info("MIDI Teleop Node started!")
        self.get_logger().info("Key mapping:")
        self.get_logger().info("  C4 (60): Forward")
        self.get_logger().info("  D4 (62): Backward")
        self.get_logger().info("  E4 (64): Turn Left")
        self.get_logger().info("  F4 (65): Turn Right")
        self.get_logger().info("  G4 (67): Stop")

    def midi_callback(self, event, data=None):
        """Callback function for MIDI input"""
        message, deltatime = event
        
        if len(message) >= 3:
            status = message[0]
            note = message[1]
            velocity = message[2]
            
            # Note on (status 144 + channel, or 0x90)
            if status >= 144 and status <= 159 and velocity > 0:
                self.handle_note_on(note, velocity)
            # Note off (status 128 + channel, or 0x80) or note on with velocity 0
            elif (status >= 128 and status <= 143) or (status >= 144 and status <= 159 and velocity == 0):
                self.handle_note_off(note)

    def handle_note_on(self, note, velocity):
        """Handle MIDI note on event"""
        if note in self.key_mapping:
            action = self.key_mapping[note]
            self.active_keys.add(note)
            
            # Normalize velocity (0-127) to speed factor (0-1)
            speed_factor = velocity / 127.0
            
            self.get_logger().info(f"Note ON: {note} ({action}) - velocity: {velocity}")
            self.update_movement(speed_factor)

    def handle_note_off(self, note):
        """Handle MIDI note off event"""
        if note in self.key_mapping and note in self.active_keys:
            action = self.key_mapping[note]
            self.active_keys.discard(note)
            
            self.get_logger().info(f"Note OFF: {note} ({action})")
            self.update_movement()

    def update_movement(self, speed_factor=1.0):
        """Update the current movement based on active keys"""
        twist = Twist()
        
        # Process active keys
        for note in self.active_keys:
            action = self.key_mapping[note]
            
            if action == 'forward':
                twist.linear.x = self.max_linear_speed * speed_factor
            elif action == 'backward':
                twist.linear.x = -self.max_linear_speed * speed_factor
            elif action == 'left':
                twist.angular.z = self.max_angular_speed * speed_factor
            elif action == 'right':
                twist.angular.z = -self.max_angular_speed * speed_factor
            elif action == 'stop':
                twist.linear.x = 0.0
                twist.angular.z = 0.0
                self.active_keys.clear()  # Clear all active keys when stop is pressed
                break
        
        self.current_twist = twist

    def publish_cmd_vel(self):
        """Publish the current cmd_vel"""
        self.cmd_vel_pub.publish(self.current_twist)

    def destroy_node(self):
        """Clean up MIDI resources"""
        if hasattr(self, 'midiin'):
            self.midiin.close_port()
        super().destroy_node()


def main(args=None):
    rclpy.init(args=args)
    
    try:
        node = MidiTeleopNode()
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    except Exception as e:
        print(f"Error: {e}")
    finally:
        if 'node' in locals():
            node.destroy_node()
        rclpy.shutdown()


if __name__ == '__main__':
    main()