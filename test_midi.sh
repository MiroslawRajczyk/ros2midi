#!/bin/bash

# Test script for ros2midi package

echo "Starting ROS2 MIDI Teleop Test"
echo "==============================="

# Source the workspace
source install/setup.bash

echo "Available ROS2 nodes:"
ros2 pkg executables ros2midi

echo ""
echo "To test the MIDI teleop node:"
echo "1. Make sure you have a MIDI controller connected"
echo "2. Run: ros2 run ros2midi midi_teleop"
echo "3. Or use the launch file: ros2 launch ros2midi midi_teleop.launch.py"
echo ""
echo "MIDI Key Mapping:"
echo "  C4 (note 60): Move forward"
echo "  D4 (note 62): Move backward"
echo "  E4 (note 64): Turn left"
echo "  F4 (note 65): Turn right"
echo "  G4 (note 67): Stop"
echo ""
echo "Monitor cmd_vel output with: ros2 topic echo /cmd_vel"