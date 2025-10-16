#!/usr/bin/env python3
"""
UDP Client Implementation - Professional Edition
Demonstrates UDP packet sending, connectionless communication, and broadcast support.
Enhanced with better error handling, logging, and professional structure.
"""

import socket
import time
import json
import logging
import sys
from datetime import datetime
from typing import Optional, Dict, Tuple
from contextlib import contextmanager

class UDPClient:
    def __init__(self, host: str = 'localhost', port: int = 8889):
        self.host = host
        self.port = port
        self.socket: Optional[socket.socket] = None
        self.connected = False
        self.start_time = None
        self.packets_sent = 0
        self.packets_received = 0
        self.bytes_sent = 0
        self.bytes_received = 0
        
        # Setup logging
        self.logger = logging.getLogger(f'UDPClient-{port}')
        self.logger.setLevel(logging.INFO)
        
        # Validate configuration
        self._validate_config()
    
    def _validate_config(self):
        """Validate client configuration"""
        if not isinstance(self.port, int) or not (1 <= self.port <= 65535):
            raise ValueError(f"Invalid port number: {self.port}. Must be between 1-65535")
        
        if not self.host or not isinstance(self.host, str):
            raise ValueError(f"Invalid host: {self.host}")
        
        self.logger.info(f"Configuration validated - Host: {self.host}, Port: {self.port}")
    
    @contextmanager
    def _socket_context(self):
        """Context manager for socket operations"""
        try:
            yield
        except Exception as e:
            self.logger.error(f"Socket operation failed: {e}")
            raise
        
    def connect(self) -> bool:
        """Initialize UDP socket (no actual connection in UDP)."""
        try:
            # Create UDP socket
            self.socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            
            # Set socket timeout
            self.socket.settimeout(5.0)
            
            # Enable broadcast
            self.socket.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
            
            self.connected = True
            self.start_time = datetime.now()
            
            print(f"UDP Client initialized")
            print(f" Target server: {self.host}:{self.port}")
            print(f" Note: UDP is connectionless - no handshake required")
            print(f" Started at: {self.start_time.strftime('%H:%M:%S')}")
            print("-" * 50)
            
            return True
            
        except Exception as e:
            print(f" Client initialization error: {e}")
            return False
    
    def send_packet(self, message: str) -> Optional[str]:
        """Send UDP packet to server and receive response."""
        if not self.connected or not self.socket:
            print(" Client not initialized")
            return None
        
        try:
            # Encode and send packet
            data = message.encode('utf-8')
            self.socket.sendto(data, (self.host, self.port))
            self.bytes_sent += len(data)
            self.packets_sent += 1
            
            print(f" Sent packet #{self.packets_sent}: {message}")
            print(f" Packet size: {len(data)} bytes")
            
            # Try to receive response
            try:
                response_data, server_address = self.socket.recvfrom(1024)
                response = response_data.decode('utf-8')
                self.bytes_received += len(response_data)
                self.packets_received += 1
                
                print(f" Received from {server_address[0]}:{server_address[1]}: {response}")
                return response
                
            except socket.timeout:
                print(" No response received (timeout)")
                return None
            except ConnectionResetError:
                print(" Connection reset by server")
                return None
            except OSError as e:
                if e.winerror == 10054:  # Connection reset by peer
                    print(" Connection closed by server")
                    return None
                else:
                    print(f" Network error: {e}")
                    return None
                
        except Exception as e:
            print(f" Communication error: {e}")
            return None
    
    def send_broadcast(self, message: str, broadcast_port: int = 8889) -> int:
        """Send broadcast packet to all hosts on the network."""
        if not self.connected or not self.socket:
            print(" Client not initialized")
            return 0
        
        try:
            data = message.encode('utf-8')
            broadcast_address = ('255.255.255.255', broadcast_port)
            
            self.socket.sendto(data, broadcast_address)
            self.bytes_sent += len(data)
            self.packets_sent += 1
            
            print(f" Broadcast sent: {message}")
            print(f" Packet size: {len(data)} bytes")
            print(f" Broadcast address: {broadcast_address[0]}:{broadcast_address[1]}")
            
            return 1
            
        except Exception as e:
            print(f" Broadcast error: {e}")
            return 0
    
    def interactive_mode(self):
        """Run interactive client mode."""
        if not self.connected:
            print(" Client not initialized")
            return
        
        print("\n Interactive Mode - Type commands or 'help' for options")
        print(" Commands: hello, time, stats, ping, echo <text>, broadcast, quit")
        print("-" * 50)
        
        while self.connected:
            try:
                # Get user input
                message = input("UDP Client> ").strip()
                
                if not message:
                    continue
                
                # Handle special commands
                if message.lower() == 'broadcast':
                    broadcast_msg = input("Broadcast message: ").strip()
                    if broadcast_msg:
                        self.send_broadcast(broadcast_msg)
                    continue
                
                # Send packet and get response
                response = self.send_packet(message)
                
                # Check for quit command
                if message.lower() == 'quit':
                    print(" Stopping client...")
                    break
                
            except KeyboardInterrupt:
                print("\n Interrupted by user")
                break
            except EOFError:
                print("\n End of input")
                break
    
    def demo_mode(self):
        """Run demonstration mode with predefined messages."""
        if not self.connected:
            print(" Client not initialized")
            return
        
        print("\n Running UDP Demo Mode")
        print("=" * 50)
        
        # Demo messages
        demo_messages = [
            "hello",
            "time",
            "ping",
            "echo This is a UDP test message",
            "stats",
            "server_stats",
            "quit"
        ]
        
        for i, message in enumerate(demo_messages, 1):
            print(f"\n--- Demo Step {i} ---")
            print(f" Sending: {message}")
            
            response = self.send_packet(message)
            
            if response is None and message != "quit":
                print("  No response received (this is normal for UDP)")
            
            # Small delay between packets
            time.sleep(1)
        
        # Demonstrate broadcast
        print(f"\n--- Broadcast Demo ---")
        self.send_broadcast("Hello from UDP client broadcast!")
    
    def performance_test(self, num_packets: int = 10):
        """Run performance test with multiple packets."""
        if not self.connected:
            print(" Client not initialized")
            return
        
        print(f"\n Performance Test - Sending {num_packets} packets")
        print("=" * 50)
        print(" Note: UDP is connectionless - some packets may not receive responses")
        print(" This is normal behavior for UDP communication")
        print("-" * 50)
        
        # Test server connectivity first
        print(" Testing server connectivity...")
        test_response = self.send_packet("ping")
        if test_response:
            print(" Server is responding - proceeding with performance test")
        else:
            print(" Warning: Server not responding to ping - performance test may show low success rate")
        print("-" * 50)
        
        start_time = time.time()
        successful_packets = 0
        failed_packets = 0
        
        for i in range(num_packets):
            message = f"test_packet_{i+1}"
            response = self.send_packet(message)
            
            if response:
                successful_packets += 1
            else:
                failed_packets += 1
            
            # Small delay to avoid overwhelming the server
            time.sleep(0.1)
        
        end_time = time.time()
        total_time = end_time - start_time
        
        print(f"\n Performance Results:")
        print(f"   Packets sent: {num_packets}")
        print(f"   Successful responses: {successful_packets}")
        print(f"   No response received: {failed_packets}")
        print(f"   Response rate: {(successful_packets/num_packets)*100:.1f}%")
        print(f"   Total time: {total_time:.2f} seconds")
        print(f"   Packets per second: {num_packets/total_time:.2f}")
        
        if failed_packets > 0:
            print(f"\n Note: {failed_packets} packets did not receive responses.")
            print(" This is normal for UDP - it's a connectionless protocol.")
            print(" The server may be busy or the packets may be lost.")
    
    def get_stats(self) -> Dict:
        """Get client statistics."""
        if not self.start_time:
            return {"error": "Not initialized"}
        
        uptime = datetime.now() - self.start_time
        
        return {
            "target_server": f"{self.host}:{self.port}",
            "connected": self.connected,
            "uptime": str(uptime).split('.')[0],
            "packets_sent": self.packets_sent,
            "packets_received": self.packets_received,
            "bytes_sent": self.bytes_sent,
            "bytes_received": self.bytes_received,
            "start_time": self.start_time.strftime('%H:%M:%S')
        }
    
    def disconnect(self):
        """Disconnect client and clean up resources."""
        if self.socket:
            try:
                self.socket.close()
            except:
                pass
        
        self.connected = False
        
        print(" UDP Client disconnected")
        print(" Final Statistics:")
        stats = self.get_stats()
        for key, value in stats.items():
            if key != "error":
                print(f"   {key}: {value}")

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('udp_client.log', encoding='utf-8')
        ]
    )

def main():
    """Main function to run the UDP client."""
    # Setup logging
    setup_logging()
    
    print("UDP Client - Professional Edition")
    print("=" * 50)
    
    # Parse command line arguments
    host = 'localhost'
    port = 8889
    mode = 'interactive'
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'demo':
            mode = 'demo'
        elif sys.argv[1] == 'interactive':
            mode = 'interactive'
        elif sys.argv[1] == 'perf':
            mode = 'performance'
        else:
            print("ERROR: Usage: python udp_client.py [demo|interactive|perf]")
            return
    
    try:
        # Create and initialize client
        client = UDPClient(host, port)
        
        if not client.connect():
            print("ERROR: Failed to initialize UDP client")
            return
        
        if mode == 'demo':
            client.demo_mode()
        elif mode == 'performance':
            client.performance_test(20)
        else:
            client.interactive_mode()
            
    except KeyboardInterrupt:
        print("\nSTOP: Client interrupted by user")
    except Exception as e:
        print(f"\nERROR: Client error: {e}")
        sys.exit(1)
    finally:
        if 'client' in locals():
            client.disconnect()

if __name__ == "__main__":
    main()
