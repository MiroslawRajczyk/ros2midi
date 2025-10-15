#!/usr/bin/env python3

"""
Simple MIDI simulator for testing the ros2midi package
This script sends MIDI notes to test the teleop functionality
"""

import rtmidi
import time
import sys

def main():
    # Create MIDI output
    midiout = rtmidi.MidiOut()
    
    # Try to connect to the ROS2 MIDI Input virtual port
    available_ports = midiout.get_ports()
    print(f"Available MIDI output ports: {available_ports}")
    
    target_port = None
    for i, port in enumerate(available_ports):
        if "ROS2 MIDI Input" in port:
            target_port = i
            break
    
    if target_port is not None:
        midiout.open_port(target_port)
        print(f"Connected to: {available_ports[target_port]}")
    else:
        print("ROS2 MIDI Input port not found. Creating virtual port.")
        midiout.open_virtual_port("MIDI Test Output")
    
    print("\nMIDI Test Commands:")
    print("1 - Forward (C4)")
    print("2 - Backward (D4)")
    print("3 - Left (E4)")
    print("4 - Right (F4)")
    print("5 - Stop (G4)")
    print("q - Quit")
    print("\nPress keys and Enter to send MIDI notes...")
    
    note_mapping = {
        '1': 60,  # C4 - Forward
        '2': 62,  # D4 - Backward
        '3': 64,  # E4 - Left
        '4': 65,  # F4 - Right
        '5': 67,  # G4 - Stop
    }
    
    try:
        while True:
            user_input = input().strip().lower()
            
            if user_input == 'q':
                break
            elif user_input in note_mapping:
                note = note_mapping[user_input]
                velocity = 100  # Medium velocity
                
                # Send note on
                note_on = [0x90, note, velocity]  # Note on, channel 1
                midiout.send_message(note_on)
                print(f"Sent: Note ON {note} (velocity {velocity})")
                
                # Wait a bit, then send note off
                time.sleep(0.1)
                note_off = [0x80, note, 0]  # Note off, channel 1
                midiout.send_message(note_off)
                print(f"Sent: Note OFF {note}")
            else:
                print("Unknown command. Use 1-5 or 'q' to quit.")
                
    except KeyboardInterrupt:
        pass
    finally:
        midiout.close_port()
        print("\nMIDI simulator closed.")

if __name__ == '__main__':
    main()