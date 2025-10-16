# Wireshark Lab Guide: TCP and UDP Protocol Analysis

## Table of Contents
1. [Introduction](#introduction)
2. [Prerequisites](#prerequisites)
3. [Lab Setup](#lab-setup)
4. [TCP Analysis](#tcp-analysis)
5. [UDP Analysis](#udp-analysis)
6. [Advanced Analysis](#advanced-analysis)
7. [Troubleshooting](#troubleshooting)
8. [Lab Exercises](#lab-exercises)
9. [Reference Materials](#reference-materials)

## Introduction

This comprehensive lab guide provides structured exercises for analyzing TCP and UDP protocols using Wireshark. The lab is designed to enhance understanding of network protocols through hands-on packet analysis, connection establishment, data transfer mechanisms, and protocol behavior observation.

### Learning Objectives
- Understand TCP 3-way handshake process
- Analyze TCP reliable data transfer mechanisms
- Examine UDP connectionless communication
- Compare TCP vs UDP protocol characteristics
- Master Wireshark filtering and analysis techniques
- Develop network troubleshooting skills

## Prerequisites

### Software Requirements
- **Wireshark**: Version 3.0 or higher
- **Python**: Version 3.7 or higher
- **Operating System**: Windows 10+, Linux (Ubuntu 18.04+), or macOS 10.14+

### Knowledge Prerequisites
- Basic understanding of networking concepts
- Familiarity with OSI model layers
- Basic command-line interface usage
- Understanding of IP addressing

### Network Requirements
- Localhost access (127.0.0.1)
- Loopback interface availability
- No firewall blocking local connections

## Lab Setup

### Method 1: Quick Start (Recommended)
1. **Launch the application**:
   ```cmd
   startup.bat
   ```
2. **Select option 1**: Start Wireshark
3. **Configure Wireshark**:
   - Select "Npcap Loopback Adapter" interface
   - Apply filter: `tcp.port == 8888 or udp.port == 8889`
   - Start packet capture
4. **Select option 2**: Run Demo (Generate Traffic)

### Method 2: Manual Setup
1. **Start Wireshark**:
   - Open Wireshark
   - Select appropriate interface:
     - **Windows**: "Npcap Loopback Adapter" or "Loopback: lo0"
     - **Linux**: "lo" (loopback interface)
     - **macOS**: "lo0" (loopback interface)
   - Click "Start" to begin packet capture

2. **Configure Display Filters**:
   ```
   # For TCP analysis
   tcp.port == 8888
   
   # For UDP analysis
   udp.port == 8889
   
   # For both protocols
   tcp.port == 8888 or udp.port == 8889
   ```

   **⚠️ TROUBLESHOOTING: If no packets show up:**
   - **Check Interface**: Select "Npcap Loopback Adapter" (Windows) or "lo" (Linux/macOS)
   - **Try Alternative Filters**: `port 8888 or port 8889` or `host 127.0.0.1 and (port 8888 or port 8889)`
   - **Startup Order**: Start Wireshark → Apply filter → Start capture → Run server → Run client
   - **Run as Admin**: Right-click Wireshark → "Run as administrator"

3. **Run the demonstration**:
   ```cmd
   python demo.py
   ```

## TCP Analysis

### 1. TCP 3-Way Handshake

The TCP 3-way handshake establishes a reliable connection between client and server.

#### Exercise 1.1: Identify Handshake Packets
1. **Filter**: `tcp.port == 8888`
2. **Look for three consecutive packets**:
   - **Packet 1 (SYN)**: Client → Server
   - **Packet 2 (SYN-ACK)**: Server → Client  
   - **Packet 3 (ACK)**: Client → Server

#### Exercise 1.2: Analyze Handshake Details

**SYN Packet Analysis**:
- **Source Port**: Random high port (e.g., 50000+)
- **Destination Port**: 8888
- **Flags**: SYN=1, ACK=0
- **Sequence Number**: Random initial value
- **Acknowledgment Number**: 0
- **Window Size**: Client's receive window

**SYN-ACK Packet Analysis**:
- **Source Port**: 8888
- **Destination Port**: Client's port
- **Flags**: SYN=1, ACK=1
- **Sequence Number**: Server's initial sequence number
- **Acknowledgment Number**: Client's sequence number + 1
- **Window Size**: Server's receive window

**ACK Packet Analysis**:
- **Source Port**: Client's port
- **Destination Port**: 8888
- **Flags**: SYN=0, ACK=1
- **Sequence Number**: Client's sequence number + 1
- **Acknowledgment Number**: Server's sequence number + 1

#### Exercise 1.3: Timing Analysis
- **Measure RTT**: Time between SYN and SYN-ACK
- **Connection Time**: Total handshake duration
- **Window Size**: Compare client vs server windows

### 2. TCP Data Transfer

#### Exercise 2.1: Data Segment Analysis
1. **Filter**: `tcp.port == 8888 and tcp.flags.push == 1`
2. **Observe**:
   - PSH flag in TCP header
   - Data payload in packet
   - Sequence number progression
   - Acknowledgment numbers

#### Exercise 2.2: Flow Control Analysis
1. **Filter**: `tcp.port == 8888`
2. **Track**:
   - Window size changes
   - Zero-window conditions
   - Flow control mechanisms

#### Exercise 2.3: Acknowledgment Analysis
1. **Filter**: `tcp.port == 8888 and tcp.flags.ack == 1`
2. **Observe**:
   - ACK-only packets
   - Cumulative acknowledgments
   - Selective acknowledgments (if present)

### 3. TCP Connection Termination

#### Exercise 3.1: Identify Termination Sequence
1. **Filter**: `tcp.port == 8888 and tcp.flags.fin == 1`
2. **Look for 4-way handshake**:
   - FIN (client → server)
   - ACK (server → client)
   - FIN (server → client)
   - ACK (client → server)

#### Exercise 3.2: State Analysis
- **FIN_WAIT_1**: Client sends FIN, waits for ACK
- **CLOSE_WAIT**: Server receives FIN, sends ACK
- **FIN_WAIT_2**: Client receives ACK, waits for server FIN
- **TIME_WAIT**: Both sides closed, waiting for final ACK

## UDP Analysis

### 1. UDP Packet Structure

#### Exercise 1.1: Basic UDP Analysis
1. **Filter**: `udp.port == 8889`
2. **Examine UDP header**:
   - **Source Port**: 16 bits
   - **Destination Port**: 16 bits
   - **Length**: 16 bits (header + data)
   - **Checksum**: 16 bits

#### Exercise 1.2: Compare with TCP
- **No connection establishment**: Direct packet sending
- **No acknowledgments**: Best-effort delivery
- **No flow control**: No window size field
- **Simple header**: Only 8 bytes vs 20+ for TCP

### 2. UDP Communication Patterns

#### Exercise 2.1: Request-Response Analysis
1. **Filter**: `udp.port == 8889`
2. **Identify patterns**:
   - Client requests
   - Server responses
   - No connection state tracking

#### Exercise 2.2: Broadcast Analysis
1. **Filter**: `udp.dstport == 8889 and ip.dst == 255.255.255.255`
2. **Compare**:
   - Broadcast vs unicast packets
   - Network behavior differences

## Advanced Analysis

### 1. Protocol Comparison

#### Exercise 1.1: Packet Count Analysis
1. **Statistics → Protocol Hierarchy**
2. **Compare**:
   - TCP vs UDP packet counts
   - Byte counts
   - Protocol percentages

#### Exercise 1.2: Performance Analysis
1. **Statistics → Conversations**
2. **Analyze**:
   - Connection patterns
   - Data transfer rates
   - Error rates

### 2. Flow Analysis

#### Exercise 2.1: Flow Graph
1. **Statistics → Flow Graph**
2. **Visualize**:
   - Connection establishment
   - Data flow patterns
   - Connection termination

#### Exercise 2.2: IO Graph
1. **Statistics → IO Graph**
2. **Analyze**:
   - Traffic patterns over time
   - Bandwidth utilization
   - Protocol distribution

### 3. Error Analysis

#### Exercise 3.1: Retransmission Detection
1. **Filter**: `tcp.analysis.retransmission`
2. **Analyze**:
   - Retransmission causes
   - Timing patterns
   - Network conditions

#### Exercise 3.2: Error Detection
1. **Filter**: `tcp.analysis.flags`
2. **Identify**:
   - Duplicate ACKs
   - Out-of-order packets
   - Connection resets

## Troubleshooting

### Common Issues

#### 1. No Packets Captured (MOST COMMON ISSUE)
**Symptoms**: Empty capture window, no packets showing up
**Root Causes & Solutions**:

**A. Wrong Interface Selection (90% of cases)**
- **Problem**: Capturing on physical network adapter instead of loopback
- **Solution**: Select correct interface:
  - **Windows**: "Npcap Loopback Adapter" or "Loopback: lo0"
  - **Linux**: "lo" (loopback interface)
  - **macOS**: "lo0" (loopback interface)
- **How to verify**: Look for "Loopback" or "lo" in interface name

**B. Filter Syntax Errors**
- **Problem**: Incorrect filter syntax
- **Working filters**:
  ```
  tcp.port == 8888
  udp.port == 8889
  tcp.port == 8888 or udp.port == 8889
  port 8888 or port 8889
  host 127.0.0.1 and (port 8888 or port 8889)
  ```

**C. Applications Not Running**
- **Problem**: Starting Wireshark before applications
- **Solution**: Correct startup sequence:
  1. Start Wireshark with loopback interface
  2. Apply filter: `tcp.port == 8888 or udp.port == 8889`
  3. Start capturing
  4. Run server: `python tcp_server.py`
  5. Run client: `python tcp_client.py`

**D. Windows Security Issues**
- **Problem**: Firewall/antivirus blocking local traffic
- **Solutions**:
  - Run Wireshark as Administrator
  - Temporarily disable Windows Firewall
  - Add Python.exe to firewall exceptions
  - Check antivirus settings

**E. Npcap Installation Issues**
- **Problem**: Npcap not properly installed
- **Solutions**:
  - Reinstall Npcap with "WinPcap API-compatible Mode"
  - Restart computer after installation
  - Run Wireshark as Administrator

#### 2. Missing Packets
**Symptoms**: Incomplete capture
**Solutions**:
- Check capture filters
- Verify port numbers
- Look for dropped packets
- Increase capture buffer

#### 3. Analysis Confusion
**Symptoms**: Difficult to follow packet flow
**Solutions**:
- Use proper display filters
- Follow packet sequence numbers
- Check protocol details
- Use conversation analysis

### Debugging Techniques

#### 1. Filter Debugging
- Test filters with simple patterns
- Use `tcp` or `udp` before specific filters
- Check for typos in filter syntax

#### 2. Connection Debugging
- Verify server is running
- Check port availability
- Monitor connection states
- Analyze error messages

## Lab Exercises

### Beginner Level

#### Exercise 1: Basic Packet Capture
1. Start Wireshark with loopback interface
2. Apply filter: `tcp.port == 8888 or udp.port == 8889`
3. Run the demo application
4. Identify and count TCP vs UDP packets

#### Exercise 2: TCP Handshake Analysis
1. Filter for TCP packets: `tcp.port == 8888`
2. Identify the 3-way handshake
3. Measure connection establishment time
4. Analyze sequence numbers

### Intermediate Level

#### Exercise 3: Data Transfer Analysis
1. Filter for data packets: `tcp.flags.push == 1`
2. Analyze data segment sizes
3. Track acknowledgment patterns
4. Measure throughput

#### Exercise 4: UDP Communication Analysis
1. Filter for UDP packets: `udp.port == 8889`
2. Identify request-response pairs
3. Analyze packet timing
4. Compare with TCP behavior

### Advanced Level

#### Exercise 5: Performance Analysis
1. Use Statistics → Conversations
2. Analyze connection patterns
3. Measure data transfer rates
4. Identify performance bottlenecks

#### Exercise 6: Error Analysis
1. Filter for retransmissions
2. Analyze error patterns
3. Identify network issues
4. Propose solutions

## Reference Materials

### RFC Standards
- **RFC 793**: Transmission Control Protocol
- **RFC 768**: User Datagram Protocol
- **RFC 1122**: Requirements for Internet Hosts

### Wireshark Resources
- [Wireshark User's Guide](https://www.wireshark.org/docs/wsug_html/)
- [Wireshark Display Filters](https://www.wireshark.org/docs/wsug_html_chunked/ChWorkDisplayFilterSection.html)
- [Wireshark Statistics](https://www.wireshark.org/docs/wsug_html_chunked/ChStatMenuSection.html)

### Additional Reading
- **TCP/IP Illustrated, Volume 1** by W. Richard Stevens
- **Computer Networks** by Andrew S. Tanenbaum
- **Network Analysis Using Wireshark** by Laura Chappell

### Online Resources
- [Wireshark Sample Captures](https://wiki.wireshark.org/SampleCaptures)
- [TCP/IP Protocol Suite](https://www.ietf.org/rfc/rfc793.txt)
- [Network Protocol Analysis](https://www.networkworld.com/article/2225422/network-protocol-analysis.html)

---

**Lab Completion Checklist**:
- [ ] Successfully captured TCP and UDP packets
- [ ] Identified and analyzed TCP 3-way handshake
- [ ] Observed TCP data transfer mechanisms
- [ ] Analyzed UDP connectionless communication
- [ ] Compared TCP vs UDP characteristics
- [ ] Used Wireshark filtering and statistics
- [ ] Completed assigned lab exercises
- [ ] Documented findings and observations

**Note**: This lab guide is designed for educational purposes. Always ensure you have proper authorization when analyzing network traffic in production environments.