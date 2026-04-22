"""
Script Name: ot_final.py
Purpose: This script performs passive network monitoring for Operational Technology (OT) 
         environments. It captures traffic to identify industrial protocols (Modbus, 
         DNP3, BACnet) without injecting packets into the network, ensuring zero 
         disruption to SCADA operations at Green Energy Solutions.
"""

import pyshark
import datetime

def log_data(message):
    """
    Task 4: Implement a function to log OT traffic to a file.
    Appends detected OT traffic details to ot_scan_log.txt.
    """
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] {message}\n"
    
    try:
        with open("ot_scan_log.txt", "a") as log_file:
            log_file.write(log_entry)
    except Exception as e:
        print(f"Failed to write to log file: {e}")

def filter_ot_traffic(packet):
    """
    Task 3: Filters packets to identify OT-related traffic.
    Extracts source, destination, and protocol metadata.
    """
    try:
        # Check if the packet contains common industrial protocols
        if 'MODBUS' in packet or 'DNP3' in packet or 'BACnet' in packet:
            src_ip = packet.ip.src
            dest_ip = packet.ip.dst
            protocol = packet.highest_layer
            
            message = f"OT Traffic Detected: {protocol} from {src_ip} to {dest_ip}"
            print(message)  # Optional: Print to console for real-time visibility
            log_data(message)
            
    except AttributeError:
        # Ignore packets without IP or protocol layers (non-IP traffic)
        pass

def capture_packets(interface):
    """
    Task 2 & 6: Capture packets passively and handle errors.
    Uses PyShark to sniff traffic on the specified interface.
    """
    try:
        print(f"Listening on {interface}...")
        # LiveCapture is passive by default
        capture = pyshark.LiveCapture(interface=interface)
        
        # Capture a small burst of 50 packets to process
        for packet in capture.sniff_continuously(packet_count=50):
            try:
                filter_ot_traffic(packet)
            except Exception as e:
                # Task 6: Error handling inside the loop prevents the whole script from crashing
                print(f"Error processing packet: {e}")
                
    except Exception as e:
        print(f"Error capturing packets: {e}")

def main():
    """
    Main entry point for the script. 
    Update 'eth0' or 'wlan0' to match your machine's OT-connected interface.
    """
    # Define the interface to monitor (e.g., 'eth0', 'Ethernet', 'en0')
    target_interface = 'eth0' 
    capture_packets(target_interface)

# Task 7: Document Usage and Deployment
if __name__ == "__main__":
    print("--- Passive Scanning Script for OT Environment ---")
    print("Description: Monitors SCADA traffic without interference.")
    print("Ensure you have the correct network interface configured.")
    print("Logs will be stored in ot_scan_log.txt")
    print("--------------------------------------------------")
    main()