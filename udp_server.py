#!/usr/bin/env python3
"""
UDP Server Implementation - Professional Edition
Demonstrates UDP packet handling, connectionless communication, and broadcast support.
Enhanced with better error handling, logging, and professional structure.
"""

import socket
import threading
import time
import json
import logging
import signal
import sys
from datetime import datetime
from typing import Dict, List, Tuple, Optional
from contextlib import contextmanager

class UDPServer:
    def __init__(self, host: str = 'localhost', port: int = 8889):
        self.host = host
        self.port = port
        self.server_socket: Optional[socket.socket] = None
        self.clients: Dict[Tuple[str, int], Dict] = {}
        self.running = False
        self.packet_count = 0
        self.total_bytes_sent = 0
        self.total_bytes_received = 0
        self.start_time: Optional[datetime] = None
        self.shutdown_event = threading.Event()
        
        # Setup logging
        self.logger = logging.getLogger(f'UDPServer-{port}')
        self.logger.setLevel(logging.INFO)
        
        # Setup signal handlers for graceful shutdown
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
        # Validate configuration
        self._validate_config()
    
    def _validate_config(self):
        """Validate server configuration"""
        if not isinstance(self.port, int) or not (1 <= self.port <= 65535):
            raise ValueError(f"Invalid port number: {self.port}. Must be between 1-65535")
        
        if not self.host or not isinstance(self.host, str):
            raise ValueError(f"Invalid host: {self.host}")
        
        self.logger.info(f"Configuration validated - Host: {self.host}, Port: {self.port}")
    
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals gracefully"""
        self.logger.info(f"Received signal {signum}, initiating graceful shutdown...")
        self.stop()
    
    @contextmanager
    def _socket_context(self):
        """Context manager for socket operations"""
        try:
            yield
        except Exception as e:
            self.logger.error(f"Socket operation failed: {e}")
            raise
        
    def start(self):
        """Start the UDP server and listen for packets."""
        try:
            with self._socket_context():
                # Create UDP socket
                self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
                
                # Set socket options
                self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                
                # Enable broadcast
                self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
                
                # Bind to host and port
                self.server_socket.bind((self.host, self.port))
                
                # Set socket timeout for non-blocking operation
                self.server_socket.settimeout(1.0)
                
                self.running = True
                self.start_time = datetime.now()
                
                self.logger.info(f"UDP Server started on {self.host}:{self.port}")
                print(f"UDP Server started on {self.host}:{self.port}")
                print(f"Listening for UDP packets...")
                print(f"Use Wireshark to capture packets on localhost")
                print(f"Filter: udp.port == {self.port}")
                print(f"Note: UDP is connectionless - no handshake required")
                print(f"Started at: {self.start_time.strftime('%H:%M:%S')}")
                print("=" * 60)
                print("TROUBLESHOOTING: If Wireshark shows no packets:")
                print("- Check you're using LOOPBACK interface (not Wi-Fi/Ethernet)")
                print("- Try filter: port 8889 or host 127.0.0.1 and port 8889")
                print("- Run Wireshark as Administrator")
                print("=" * 60)
            
            # Main packet processing loop
            while self.running:
                try:
                    # Receive packet (blocks until packet arrives)
                    data, client_address = self.server_socket.recvfrom(1024)
                    
                    # Process packet in separate thread
                    packet_thread = threading.Thread(
                        target=self.process_packet,
                        args=(data, client_address),
                        daemon=True
                    )
                    packet_thread.start()
                    
                except socket.timeout:
                    # Timeout is normal - continue listening
                    continue
                except OSError as e:
                    if self.running:
                        print(f" Error receiving packet: {e}")
                    break
                except Exception as e:
                    print(f" Server error: {e}")
                    break
                    
        except Exception as e:
            print(f" Server startup error: {e}")
        finally:
            self.stop()
    
    def process_packet(self, data: bytes, client_address: Tuple[str, int]):
        """Process incoming UDP packet."""
        try:
            # Update statistics
            self.packet_count += 1
            self.total_bytes_received += len(data)
            
            # Decode message
            message = data.decode('utf-8')
            
            # Update client info
            if client_address not in self.clients:
                self.clients[client_address] = {
                    'address': client_address,
                    'first_seen': datetime.now(),
                    'last_seen': datetime.now(),
                    'packets_sent': 0,
                    'packets_received': 1,
                    'bytes_sent': 0,
                    'bytes_received': len(data)
                }
            else:
                self.clients[client_address]['last_seen'] = datetime.now()
                self.clients[client_address]['packets_received'] += 1
                self.clients[client_address]['bytes_received'] += len(data)
            
            print(f" Packet #{self.packet_count} from {client_address[0]}:{client_address[1]}")
            print(f" Size: {len(data)} bytes")
            print(f" Message: {message}")
            
            # Process message and generate response
            response = self.process_message(message, client_address)
            
            # Send response back to client
            if response:
                self.send_packet(response, client_address)
            
            # Clean up old clients (not seen for 30 seconds)
            self.cleanup_old_clients()
            
        except UnicodeDecodeError:
            print(f" Invalid UTF-8 data from {client_address}")
        except Exception as e:
            print(f" Error processing packet from {client_address}: {e}")
    
    def process_message(self, message: str, client_address: Tuple[str, int]) -> Optional[str]:
        """Process incoming message and generate response."""
        message = message.strip().lower()
        
        if message == 'hello':
            return "Hello! UDP communication is working."
        elif message == 'time':
            return f"Server time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        elif message == 'stats':
            return self.get_client_stats(client_address)
        elif message == 'ping':
            return "pong"
        elif message == 'broadcast':
            return "This is a broadcast message to all clients"
        elif message.startswith('echo '):
            return f"Echo: {message[5:]}"
        elif message == 'server_stats':
            return self.get_server_stats()
        elif message == 'quit':
            return "Goodbye! (Note: UDP is connectionless)"
        else:
            return f"Unknown command: {message}. Try: hello, time, stats, ping, echo <text>, broadcast, server_stats, quit"
    
    def send_packet(self, message: str, client_address: Tuple[str, int]):
        """Send UDP packet to specific client."""
        try:
            data = message.encode('utf-8')
            self.server_socket.sendto(data, client_address)
            
            # Update statistics
            self.total_bytes_sent += len(data)
            if client_address in self.clients:
                self.clients[client_address]['packets_sent'] += 1
                self.clients[client_address]['bytes_sent'] += len(data)
            
            print(f" Sent to {client_address[0]}:{client_address[1]}: {message}")
            
        except Exception as e:
            print(f" Error sending packet to {client_address}: {e}")
    
    def broadcast_packet(self, message: str):
        """Broadcast UDP packet to all known clients."""
        if not self.clients:
            print(" No clients to broadcast to")
            return
        
        data = message.encode('utf-8')
        sent_count = 0
        
        for client_address in self.clients.keys():
            try:
                self.server_socket.sendto(data, client_address)
                sent_count += 1
            except Exception as e:
                print(f" Error broadcasting to {client_address}: {e}")
        
        print(f" Broadcast sent to {sent_count} clients: {message}")
    
    def get_client_stats(self, client_address: Tuple[str, int]) -> str:
        """Get statistics for specific client."""
        if client_address not in self.clients:
            return "Client not found"
        
        client_info = self.clients[client_address]
        first_seen = client_info['first_seen']
        last_seen = client_info['last_seen']
        
        stats = {
            'client_address': f"{client_address[0]}:{client_address[1]}",
            'first_seen': first_seen.strftime('%H:%M:%S'),
            'last_seen': last_seen.strftime('%H:%M:%S'),
            'packets_sent': client_info['packets_sent'],
            'packets_received': client_info['packets_received'],
            'bytes_sent': client_info['bytes_sent'],
            'bytes_received': client_info['bytes_received']
        }
        
        return f"Client Stats: {json.dumps(stats, indent=2)}"
    
    def get_server_stats(self) -> str:
        """Get overall server statistics."""
        uptime = datetime.now() - self.start_time if self.start_time else None
        
        stats = {
            'total_packets': self.packet_count,
            'active_clients': len(self.clients),
            'total_bytes_sent': self.total_bytes_sent,
            'total_bytes_received': self.total_bytes_received,
            'uptime': str(uptime).split('.')[0] if uptime else "Unknown",
            'start_time': self.start_time.strftime('%H:%M:%S') if self.start_time else "Unknown"
        }
        
        return f"Server Stats: {json.dumps(stats, indent=2)}"
    
    def cleanup_old_clients(self):
        """Remove clients that haven't been seen for 30 seconds."""
        current_time = datetime.now()
        old_clients = []
        
        for client_address, client_info in self.clients.items():
            if (current_time - client_info['last_seen']).seconds > 30:
                old_clients.append(client_address)
        
        for client_address in old_clients:
            del self.clients[client_address]
            print(f" Cleaned up old client: {client_address[0]}:{client_address[1]}")
    
    def stop(self):
        """Stop the server and clean up resources."""
        self.running = False
        
        if self.server_socket:
            try:
                self.server_socket.close()
            except:
                pass
        
        print(" UDP Server stopped")
        print(" Final Statistics:")
        stats = self.get_server_stats()
        print(stats)

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('udp_server.log', encoding='utf-8')
        ]
    )

def main():
    """Main function to run the UDP server."""
    # Setup logging
    setup_logging()
    
    print("UDP Server - Professional Edition")
    print("=" * 50)
    
    try:
        server = UDPServer()
        server.start()
    except KeyboardInterrupt:
        print("\nSTOP: Server interrupted by user")
    except Exception as e:
        print(f"\nERROR: Server error: {e}")
        sys.exit(1)
    finally:
        if 'server' in locals():
            server.stop()

if __name__ == "__main__":
    main()
