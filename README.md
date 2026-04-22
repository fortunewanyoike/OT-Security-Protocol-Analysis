# OT Security: Passive Network Monitoring for SCADA Environments

## 🛡️ Project Overview
This project focuses on **Operational Technology (OT) Security**, specifically the passive monitoring of industrial networks. In critical infrastructure environments (like Green Energy Solutions), active scanning can disrupt sensitive **SCADA (Supervisory Control and Data Acquisition)** operations. This tool provides a safe, non-intrusive method to identify industrial protocols and map network communications without injecting traffic.

### 🎯 Objectives
- Implement **zero-disruption** passive monitoring for sensitive OT environments.
- Identify and log critical industrial protocols including **Modbus, DNP3, and BACnet**.
- Provide real-time visibility into OT network traffic between controllers and workstations.
- Maintain a persistent audit log of detected OT communications for threat analysis.

---

## 🛠️ Technical Implementation
The tool is built using **Python** and **PyShark**, a wrapper for the TShark (Wireshark) engine, allowing for deep packet inspection within a scriptable environment.

### Key Features:
- **Passive Sniffing**: Uses `pyshark.LiveCapture` to monitor traffic without sending a single packet, preserving the stability of PLCs and RTUs.
- **Industrial Protocol Filtering**: Specifically targets the highest layers of the OSI model to extract metadata from Modbus, DNP3, and BACnet packets.
- **Error-Resilient Loop**: Implements nested exception handling to ensure continuous monitoring even when encountering malformed packets or non-IP traffic.
- **Forensic Logging**: Automatically generates `ot_scan_log.txt` with standardized timestamps, source/destination IPs, and protocol types.

---

## 🔍 Why Passive Monitoring?
In a standard IT environment, tools like Nmap are common. However, in an **OT environment**:
1. **Sensitivity**: Legacy PLCs can crash when receiving unexpected "keep-alive" or "discovery" packets.
2. **Safety**: A crashed controller in a power plant or water treatment facility can have catastrophic real-world consequences.
3. **Compliance**: Many industrial standards (e.g., NERC CIP, IEC 62443) mandate non-disruptive monitoring techniques.

---

## 📈 Use Cases
- **Asset Discovery**: Identifying hidden industrial devices communicating on the network.
- **Baseline Establishment**: Understanding "normal" communication patterns to later detect anomalies.
- **Incident Response**: Providing a log of traffic leading up to a security event in a SCADA environment.

---

## 📝 Conclusion
This project demonstrates a specialized understanding of the unique constraints of Industrial Control Systems (ICS). By prioritizing system stability and safety through passive analysis, this tool serves as a foundation for a robust OT security posture.

---
**Author**: Fortune Migwi Wanyoike  
**Role**: OT Security Analyst / Cybersecurity Student  
**Technologies**: Python, PyShark, SCADA, Industrial Protocols (Modbus, DNP3, BACnet)
