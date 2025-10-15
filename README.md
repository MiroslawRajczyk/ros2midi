# ROS2 MIDI Teleop

This package provides a ROS2 node that reads MIDI input and converts it to cmd_vel messages for robot control.

## Dependencies

Make sure you have the following Python packages installed:
```bash
pip install python-rtmidi
```

## Usage

1. Build the package:
```bash
colcon build --packages-select ros2midi
```

2. Source the workspace:
```bash
source install/setup.bash
```

3. Run the node:
```bash
ros2 run ros2midi midi_teleop
```

Or use the launch file:
```bash
ros2 launch ros2midi midi_teleop.launch.py
```

## MIDI Key Mapping

- C4 (note 60): Move forward
- D4 (note 62): Move backward  
- E4 (note 64): Turn left
- F4 (note 65): Turn right
- G4 (note 67): Stop

The velocity of the MIDI note controls the speed of movement.