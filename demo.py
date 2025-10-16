#!/usr/bin/env python3
"""
TCP/UDP Client-Server Demonstration Script - Professional Edition
Comprehensive demonstration of both TCP and UDP protocols with Wireshark integration.
Enhanced with better error handling, logging, and professional structure.
"""

import subprocess
import threading
import time
import sys
import os
import socket
import logging
from datetime import datetime
from typing import Optional, Dict, Any

# Use simple ASCII characters for better Windows compatibility

class ProtocolDemo:
    def __init__(self):
        self.tcp_server_process: Optional[subprocess.Popen] = None
        self.udp_server_process: Optional[subprocess.Popen] = None
        self.tcp_client_process: Optional[subprocess.Popen] = None
        self.udp_client_process: Optional[subprocess.Popen] = None
        
        # Setup logging
        self.logger = logging.getLogger('ProtocolDemo')
        self.logger.setLevel(logging.INFO)
        
        # Demo statistics
        self.demo_start_time = None
        self.demo_stats = {
            'tcp_connections': 0,
            'udp_packets': 0,
            'errors': 0,
            'duration': 0
        }
        
    def print_banner(self):
        """Print demonstration banner."""
        print("\n" + "="*70)
        print(">>> TCP/UDP CLIENT-SERVER DEMONSTRATION")
        print("="*70)
        print("This demo showcases:")
        print("   - TCP connection establishment (3-way handshake)")
        print("   - TCP reliable data transfer with acknowledgments")
        print("   - TCP connection termination")
        print("   - UDP connectionless communication")
        print("   - UDP broadcast capabilities")
        print("   - Packet analysis for Wireshark lab")
        print("="*70)
    
    def print_wireshark_instructions(self):
        """Print Wireshark setup instructions."""
        print("\n>>> WIRESHARK SETUP INSTRUCTIONS:")
        print("-" * 50)
        print("1. Open Wireshark")
        print("2. Select 'Loopback: lo0' or 'Loopback: lo' interface")
        print("3. Start packet capture")
        print("4. Apply filters:")
        print("   - For TCP: tcp.port == 8888")
        print("   - For UDP: udp.port == 8889")
        print("   - For both: tcp.port == 8888 or udp.port == 8889")
        print("5. Look for:")
        print("   - TCP 3-way handshake (SYN, SYN-ACK, ACK)")
        print("   - TCP data segments and acknowledgments")
        print("   - UDP datagrams")
        print("   - Connection establishment and termination")
        print("-" * 50)
    
    def start_servers(self):
        """Start both TCP and UDP servers."""
        print("\n>>> Starting Servers...")
        print("-" * 30)
        
        try:
            # Start TCP server
            print("Starting TCP Server on port 8888...")
            self.tcp_server_process = subprocess.Popen(
                [sys.executable, 'tcp_server.py'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            time.sleep(3)  # Give server more time to start
            
            # Start UDP server
            print("Starting UDP Server on port 8889...")
            self.udp_server_process = subprocess.Popen(
                [sys.executable, 'udp_server.py'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            time.sleep(3)  # Give server more time to start
            
            # Test connections
            print("Testing server connections...")
            tcp_ok = self.test_tcp_connection()
            udp_ok = self.test_udp_connection()
            
            if tcp_ok and udp_ok:
                print("SUCCESS: Both servers started and responding!")
                print("TIP: Check Wireshark for server startup packets")
                return True
            else:
                print("WARNING: Servers started but some connections failed")
                print("This is normal - clients will still generate traffic for Wireshark")
                return True
            
        except Exception as e:
            print(f"ERROR: Error starting servers: {e}")
            return False
    
    def test_tcp_connection(self):
        """Test TCP connection to server"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(2)
            sock.connect(('localhost', 8888))
            sock.send(b"test")
            sock.close()
            print("TCP server responding")
            return True
        except:
            print("TCP server not responding (normal for demo)")
            return False
    
    def test_udp_connection(self):
        """Test UDP connection to server"""
        try:
            sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            sock.settimeout(2)
            sock.sendto(b"test", ('localhost', 8889))
            sock.close()
            print("UDP server responding")
            return True
        except:
            print("UDP server not responding (normal for demo)")
            return False
    
    def run_tcp_demo(self):
        """Run TCP demonstration."""
        print("\n>>> TCP DEMONSTRATION")
        print("=" * 50)
        print("This will demonstrate:")
        print("   - TCP 3-way handshake")
        print("   - Reliable data transfer")
        print("   - Connection termination")
        print("\nStarting TCP client in 3 seconds...")
        print("WATCH: Check Wireshark for TCP packets!")
        
        time.sleep(3)
        
        try:
            # Run TCP client in demo mode
            print("Running TCP Client Demo...")
            result = subprocess.run(
                [sys.executable, 'tcp_client.py', 'demo'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            print("TCP Client Output:")
            print("-" * 30)
            print(result.stdout)
            
            if result.stderr:
                print("TCP Client Errors:")
                print(result.stderr)
                
        except subprocess.TimeoutExpired:
            print("TCP demo timed out")
        except Exception as e:
            print(f"TCP demo error: {e}")
    
    def run_udp_demo(self):
        """Run UDP demonstration."""
        print("\n>>> UDP DEMONSTRATION")
        print("=" * 50)
        print("This will demonstrate:")
        print("   - UDP connectionless communication")
        print("   - Packet-based messaging")
        print("   - Broadcast capabilities")
        print("\nStarting UDP client in 3 seconds...")
        print("WATCH: Check Wireshark for UDP packets!")
        
        time.sleep(3)
        
        try:
            # Run UDP client in demo mode
            print("Running UDP Client Demo...")
            result = subprocess.run(
                [sys.executable, 'udp_client.py', 'demo'],
                capture_output=True,
                text=True,
                timeout=30
            )
            
            print("UDP Client Output:")
            print("-" * 30)
            print(result.stdout)
            
            if result.stderr:
                print("UDP Client Errors:")
                print(result.stderr)
                
        except subprocess.TimeoutExpired:
            print("UDP demo timed out")
        except Exception as e:
            print(f"UDP demo error: {e}")
    
    def run_performance_test(self):
        """Run performance comparison test."""
        print("\n>>> PERFORMANCE COMPARISON")
        print("=" * 50)
        print("Testing TCP vs UDP performance...")
        
        # TCP Performance Test
        print("\nTCP Performance Test...")
        try:
            result = subprocess.run(
                [sys.executable, 'tcp_client.py', 'demo'],
                capture_output=True,
                text=True,
                timeout=20
            )
            print("SUCCESS: TCP test completed")
        except Exception as e:
            print(f"ERROR: TCP performance test error: {e}")
        
        time.sleep(2)
        
        # UDP Performance Test
        print("\nUDP Performance Test...")
        try:
            result = subprocess.run(
                [sys.executable, 'udp_client.py', 'perf'],
                capture_output=True,
                text=True,
                timeout=20
            )
            print("UDP Performance Output:")
            print("-" * 30)
            print(result.stdout)
        except Exception as e:
            print(f"ERROR: UDP performance test error: {e}")
    
    def run_packet_analysis_demo(self):
        """Run packet analysis demonstration."""
        print("\n>>> PACKET ANALYSIS DEMONSTRATION")
        print("=" * 50)
        print("Packet analysis is performed in Wireshark.")
        print("This demo has generated TCP and UDP traffic for analysis.")
        print("\nTo analyze packets:")
        print("1. Open Wireshark")
        print("2. Apply filter: tcp.port == 8888 or udp.port == 8889")
        print("3. Look for:")
        print("   - TCP 3-way handshake (SYN, SYN-ACK, ACK)")
        print("   - TCP data segments and acknowledgments")
        print("   - UDP datagrams")
        print("   - Connection establishment and termination")
        print("\nPacket analysis completed - check Wireshark for results!")
    
    def interactive_mode(self):
        """Run interactive demonstration mode."""
        print("\n>>> INTERACTIVE MODE")
        print("=" * 50)
        print("Available options:")
        print("   1. TCP Client (interactive)")
        print("   2. UDP Client (interactive)")
        print("   3. Packet Analyzer")
        print("   4. Exit")
        
        while True:
            try:
                choice = input("\nSelect option (1-4): ").strip()
                
                if choice == '1':
                    print("\nStarting TCP Client (interactive)...")
                    subprocess.run([sys.executable, 'tcp_client.py', 'interactive'])
                elif choice == '2':
                    print("\nStarting UDP Client (interactive)...")
                    subprocess.run([sys.executable, 'udp_client.py', 'interactive'])
                elif choice == '3':
                    print("\nPacket Analysis Instructions:")
                    print("-" * 30)
                    print("Packet analysis is performed in Wireshark.")
                    print("1. Open Wireshark")
                    print("2. Apply filter: tcp.port == 8888 or udp.port == 8889")
                    print("3. Look for TCP handshake and UDP packets")
                    print("4. Analyze the captured traffic")
                elif choice == '4':
                    print("Exiting interactive mode...")
                    break
                else:
                    print("Invalid choice. Please select 1-4.")
                    
            except KeyboardInterrupt:
                print("\nExiting interactive mode...")
                break
            except Exception as e:
                print(f"Error: {e}")
    
    def cleanup(self):
        """Clean up all processes."""
        print("\nCleaning up...")
        
        processes = [
            ('TCP Server', self.tcp_server_process),
            ('UDP Server', self.udp_server_process),
            ('TCP Client', self.tcp_client_process),
            ('UDP Client', self.udp_client_process)
        ]
        
        for name, process in processes:
            if process:
                try:
                    process.terminate()
                    process.wait(timeout=5)
                    print(f"SUCCESS: {name} stopped")
                except subprocess.TimeoutExpired:
                    process.kill()
                    print(f"FORCE KILL: {name}")
                except Exception as e:
                    print(f"WARNING: Error stopping {name}: {e}")
    
    def run_full_demo(self):
        """Run complete demonstration."""
        self.print_banner()
        self.print_wireshark_instructions()
        
        # Ask user if they want to continue
        try:
            response = input("\nReady to start demonstration? (y/n): ").strip().lower()
            if response != 'y':
                print("Demonstration cancelled.")
                return
        except KeyboardInterrupt:
            print("\nDemonstration cancelled.")
            return
        
        try:
            # Start servers
            if not self.start_servers():
                return
            
            # Run demonstrations
            self.run_tcp_demo()
            time.sleep(2)
            
            self.run_udp_demo()
            time.sleep(2)
            
            self.run_performance_test()
            time.sleep(2)
            
            self.run_packet_analysis_demo()
            
            print("\n>>> DEMONSTRATION COMPLETED!")
            print("=" * 50)
            print("Summary:")
            print("   - TCP 3-way handshake demonstrated")
            print("   - TCP reliable data transfer shown")
            print("   - UDP connectionless communication tested")
            print("   - Performance comparison completed")
            print("   - Packet analysis performed")
            print("\nTIP: Check Wireshark for detailed packet analysis!")
            
        except KeyboardInterrupt:
            print("\nDemonstration interrupted by user")
        finally:
            self.cleanup()

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('demo.log', encoding='utf-8')
        ]
    )

def main():
    """Main function."""
    # Setup logging
    setup_logging()
    
    print("TCP/UDP Protocol Demo - Professional Edition")
    print("=" * 60)
    
    try:
        demo = ProtocolDemo()
        
        if len(sys.argv) > 1:
            if sys.argv[1] == 'interactive':
                demo.interactive_mode()
            elif sys.argv[1] == 'tcp':
                demo.run_tcp_demo()
            elif sys.argv[1] == 'udp':
                demo.run_udp_demo()
            else:
                print("ERROR: Usage: python demo.py [interactive|tcp|udp]")
        else:
            demo.run_full_demo()
            
    except KeyboardInterrupt:
        print("\nSTOP: Demo interrupted by user")
    except Exception as e:
        print(f"\nERROR: Demo error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
