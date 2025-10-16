# TCP/UDP Network Protocol Analysis Tool

A comprehensive Python-based network protocol demonstration tool designed for educational purposes and Wireshark packet analysis. This tool generates controlled TCP and UDP traffic to facilitate hands-on learning of network protocols, connection establishment, data transfer mechanisms, and protocol behavior analysis.

## Overview

This project provides a complete implementation of TCP and UDP client-server applications with integrated Wireshark support for real-time packet capture and analysis. It's specifically designed for:

- **Network Engineering Education**: Understanding TCP 3-way handshake, UDP connectionless communication
- **Protocol Analysis**: Hands-on experience with packet-level network protocols
- **Wireshark Integration**: Seamless packet capture and analysis workflow
- **Educational Labs**: Structured learning environment for networking concepts

## Features

### Core Functionality
- **TCP Implementation**: Complete 3-way handshake, reliable data transfer, connection termination
- **UDP Implementation**: Connectionless communication, packet-based messaging, broadcast support
- **Real-time Traffic Generation**: Controlled packet generation for analysis
- **Cross-platform Compatibility**: Windows, Linux, and macOS support
- **Wireshark Integration**: Optimized for packet capture and analysis

### Technical Specifications
- **TCP Server/Client**: Port 8888 with full connection lifecycle management
- **UDP Server/Client**: Port 8889 with broadcast capabilities
- **Protocol Compliance**: RFC 793 (TCP) and RFC 768 (UDP) standards
- **Error Handling**: Comprehensive error detection and reporting
- **Performance Metrics**: Connection timing, packet statistics, throughput analysis

## Quick Start

### Prerequisites
- Python 3.7 or higher
- Wireshark (latest version recommended)
- Network interface with localhost access
- Basic understanding of networking concepts

### Installation

1. **Clone or download the repository**
2. **No additional dependencies required** - uses only Python standard library
3. **Verify installation**:
   ```bash
   python demo.py
   ```

### Windows Users (Recommended)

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
5. **Analyze packets** in Wireshark

### Linux/macOS Users

1. **Start Wireshark**:
   - Open Wireshark
   - Select loopback interface (`lo` on Linux, `lo0` on macOS)
   - Apply filter: `tcp.port == 8888 or udp.port == 8889`
   - Start packet capture

2. **Run the demonstration**:
   ```bash
   python demo.py
   ```

## Usage

### Interactive Mode
```bash
python demo.py
```
Provides menu-driven access to individual components.

### Individual Protocol Testing
```bash
# Run TCP demo
python demo.py

# Or run individual components directly
python tcp_server.py
python tcp_client.py
python udp_server.py
python udp_client.py
```

### Direct Server/Client Execution
```bash
# Start servers
python tcp_server.py
python udp_server.py

# Run clients
python tcp_client.py
python udp_client.py
```

## Wireshark Analysis

### Essential Filters
- **TCP Analysis**: `tcp.port == 8888`
- **UDP Analysis**: `udp.port == 8889`
- **Both Protocols**: `tcp.port == 8888 or udp.port == 8889`
- **Connection Establishment**: `tcp.flags.syn == 1`
- **Data Transfer**: `tcp.flags.push == 1`

### Key Observations

#### TCP Analysis
1. **3-Way Handshake**:
   - SYN packet (client → server)
   - SYN-ACK packet (server → client)
   - ACK packet (client → server)

2. **Data Transfer**:
   - Data segments with PSH flag
   - Acknowledgment packets
   - Window size management

3. **Connection Termination**:
   - FIN packets
   - 4-way handshake termination

#### UDP Analysis
1. **Connectionless Communication**:
   - Direct packet transmission
   - No handshake required
   - Best-effort delivery

2. **Protocol Characteristics**:
   - Simple header structure
   - No flow control
   - No acknowledgments

## Project Structure

```
├── demo.py                # Main demonstration script
├── tcp_client.py          # TCP client implementation
├── tcp_server.py          # TCP server implementation
├── udp_client.py          # UDP client implementation
├── udp_server.py          # UDP server implementation
├── startup.bat            # Windows launcher (main entry point)
├── requirements.txt       # Python dependencies
├── WIRESHARK_LAB_GUIDE.md # Comprehensive analysis guide
└── README.md             # This documentation
```

## Educational Value

This tool is designed for:

- **Protocol Learning**: Understanding TCP/IP at the packet level
- **Network Analysis**: Hands-on experience with Wireshark
- **Connection Management**: Learning connection establishment and termination
- **Performance Analysis**: Comparing TCP vs UDP characteristics
- **Troubleshooting Skills**: Network debugging and analysis techniques

## Advanced Features

### Performance Testing
The tool includes built-in performance comparison between TCP and UDP protocols, measuring:
- Connection establishment time
- Data transfer rates
- Packet loss analysis
- Throughput measurements

### Error Simulation
Controlled error conditions for learning:
- Connection timeouts
- Network interruptions
- Protocol-specific error handling

### Statistics and Monitoring
Real-time monitoring of:
- Connection counts
- Data transfer volumes
- Error rates
- Performance metrics

## Troubleshooting

### Common Issues

1. **Batch File Error ("batch label specified - check_requirements")**:
   - **Solution**: This error has been resolved in the current version
   - If you encounter this error, try running the Python files directly:
     ```cmd
     python demo.py
     python tcp_server.py
     python tcp_client.py
     ```

2. **Port Already in Use**:
   ```bash
   # Find processes using ports 8888/8889
   netstat -ano | findstr :8888
   netstat -ano | findstr :8889
   ```

3. **Wireshark Not Capturing**:
   - Verify interface selection (use loopback)
   - Check filter syntax
   - Ensure applications are running
   - Run as Administrator (Windows)

4. **Permission Denied**:
   - Windows: Run Command Prompt as Administrator
   - Linux/macOS: Use `sudo` if needed

5. **Python Module Not Found**:
   - This application uses only Python standard library
   - No additional packages need to be installed
   - Ensure you're using Python 3.7 or higher

### Getting Help
- Check `WIRESHARK_LAB_GUIDE.md` for detailed analysis steps
- Review error messages for specific guidance
- Ensure all prerequisites are properly installed

## Technical Requirements

### System Requirements
- **Operating System**: Windows 10+, Linux (Ubuntu 18.04+), macOS 10.14+
- **Python**: Version 3.7 or higher
- **Memory**: Minimum 4GB RAM
- **Storage**: 100MB available space

### Network Requirements
- Localhost access (127.0.0.1)
- Loopback interface availability
- No firewall blocking local connections

### Software Dependencies
- **Wireshark**: Version 3.0 or higher
- **Python**: Version 3.7 or higher (standard library only)
- **Network Drivers**: Npcap (Windows) or libpcap (Linux/macOS)

## Contributing

This project is designed for educational purposes. Contributions are welcome for:
- Additional protocol implementations
- Enhanced Wireshark integration
- Improved documentation
- Bug fixes and optimizations

## License

This project is released under the MIT License for educational use. See the LICENSE file for details.

## Support

For technical support or questions:
1. Check the troubleshooting section above
2. Review the Wireshark Lab Guide
3. Ensure all prerequisites are met
4. Verify network configuration

## Version History

- **v1.0**: Initial release with TCP/UDP implementation
- **v1.1**: Added Wireshark integration
- **v1.2**: Enhanced error handling and Unicode compatibility
- **v1.3**: Streamlined interface and improved documentation

---

**Note**: This tool is designed for educational and learning purposes. Always ensure you have proper authorization when analyzing network traffic in production environments.#   T C P U D P - A p p l i c a t i o n  
 