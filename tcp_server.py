#!/usr/bin/env python3
"""
TCP Server Implementation - Professional Edition
Demonstrates TCP connection establishment, data transfer, and connection termination.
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

class TCPServer:
    def __init__(self, host: str = 'localhost', port: int = 8888):
        self.host = host
        self.port = port
        self.server_socket: Optional[socket.socket] = None
        self.clients: Dict[Tuple[str, int], Dict] = {}
        self.running = False
        self.connection_count = 0
        self.total_bytes_sent = 0
        self.total_bytes_received = 0
        self.start_time: Optional[datetime] = None
        self.shutdown_event = threading.Event()
        
        # Setup logging
        self.logger = logging.getLogger(f'TCPServer-{port}')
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
        """Start the TCP server and listen for connections."""
        try:
            with self._socket_context():
                # Create TCP socket
                self.server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                
                # Set socket options for reuse
                self.server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
                
                # Set socket timeout for graceful shutdown
                self.server_socket.settimeout(1.0)
                
                # Bind to host and port
                self.server_socket.bind((self.host, self.port))
                
                # Start listening (backlog of 5)
                self.server_socket.listen(5)
                self.running = True
                self.start_time = datetime.now()
                
                self.logger.info(f"TCP Server started on {self.host}:{self.port}")
                print(f"TCP Server started on {self.host}:{self.port}")
                print(f"Listening for connections...")
                print(f"Use Wireshark to capture packets on localhost")
                print(f"Filter: tcp.port == {self.port}")
                print(f"Started at: {self.start_time.strftime('%H:%M:%S')}")
                print("=" * 60)
                print("TROUBLESHOOTING: If Wireshark shows no packets:")
                print("- Check you're using LOOPBACK interface (not Wi-Fi/Ethernet)")
                print("- Try filter: port 8888 or host 127.0.0.1 and port 8888")
                print("- Run Wireshark as Administrator")
                print("=" * 60)
            
            # Accept connections in a loop
            while self.running and not self.shutdown_event.is_set():
                try:
                    # Accept connection (blocks until client connects)
                    client_socket, client_address = self.server_socket.accept()
                    
                    # Increment connection counter
                    self.connection_count += 1
                    
                    # Create client info
                    client_info = {
                        'socket': client_socket,
                        'address': client_address,
                        'connected_at': datetime.now(),
                        'bytes_sent': 0,
                        'bytes_received': 0,
                        'messages_sent': 0,
                        'messages_received': 0,
                        'thread': None
                    }
                    
                    self.clients[client_address] = client_info
                    
                    self.logger.info(f"Client connected: {client_address[0]}:{client_address[1]}")
                    print(f"Client connected: {client_address[0]}:{client_address[1]}")
                    print(f"Total connections: {self.connection_count}")
                    
                    # Handle client in separate thread
                    client_thread = threading.Thread(
                        target=self.handle_client,
                        args=(client_socket, client_address),
                        daemon=True,
                        name=f"TCPClient-{client_address[1]}"
                    )
                    client_info['thread'] = client_thread
                    client_thread.start()
                    
                except socket.timeout:
                    # Timeout is normal - continue listening
                    continue
                except OSError as e:
                    if self.running:
                        self.logger.error(f"ERROR: Error accepting connection: {e}")
                        print(f"ERROR: Error accepting connection: {e}")
                    break
                except Exception as e:
                    self.logger.error(f"ERROR: Unexpected error in accept loop: {e}")
                    print(f"ERROR: Unexpected error: {e}")
                    break
                    
        except Exception as e:
            self.logger.error(f"ERROR: Server error: {e}")
            print(f"ERROR: Server error: {e}")
        finally:
            self.stop()
    
    def handle_client(self, client_socket: socket.socket, client_address: Tuple[str, int]):
        """Handle individual client connection."""
        client_id = f"{client_address[0]}:{client_address[1]}"
        self.logger.info(f"🔄 Starting client handler for {client_id}")
        
        try:
            # Set socket timeout to prevent hanging
            client_socket.settimeout(30.0)
            
            # Send welcome message
            welcome_msg = f"Welcome to TCP Server! Connection established at {datetime.now()}"
            self.send_message(client_socket, welcome_msg)
            
            # Main communication loop
            while self.running and not self.shutdown_event.is_set():
                try:
                    # Receive data from client
                    data = client_socket.recv(1024)
                    
                    if not data:
                        # Client disconnected gracefully
                        self.logger.info(f"Client {client_id} disconnected gracefully")
                        print(f"Client {client_id} disconnected gracefully")
                        break
                    
                    # Decode and process message
                    try:
                        message = data.decode('utf-8')
                    except UnicodeDecodeError as e:
                        self.logger.warning(f"WARNING: Invalid UTF-8 data from {client_id}: {e}")
                        error_response = "Error: Invalid UTF-8 encoding"
                        self.send_message(client_socket, error_response)
                        continue
                    
                    # Update statistics
                    self.clients[client_address]['bytes_received'] += len(data)
                    self.clients[client_address]['messages_received'] += 1
                    self.total_bytes_received += len(data)
                    
                    self.logger.debug(f"Received from {client_id}: {message}")
                    print(f"Received from {client_id}: {message}")
                    
                    # Process different message types
                    response = self.process_message(message, client_address)
                    
                    # Send response
                    if response:
                        self.send_message(client_socket, response)
                    
                    # Check for quit command
                    if message.strip().lower() == 'quit':
                        self.logger.info(f"Client {client_id} requested disconnect")
                        print(f"Client {client_id} requested disconnect")
                        break
                    
                except socket.timeout:
                    self.logger.debug(f"Timeout waiting for data from {client_id}")
                    continue
                except ConnectionResetError as e:
                    self.logger.warning(f"Connection reset by client {client_id}: {e}")
                    print(f"Connection reset by client {client_id}")
                    break
                except ConnectionAbortedError as e:
                    self.logger.warning(f"Connection aborted by client {client_id}: {e}")
                    print(f"Connection aborted by client {client_id}")
                    break
                except Exception as e:
                    self.logger.error(f"ERROR: Error handling client {client_id}: {e}")
                    print(f"ERROR: Error handling client {client_id}: {e}")
                    break
                    
        except Exception as e:
            self.logger.error(f"ERROR: Client handler error for {client_id}: {e}")
            print(f"ERROR: Client handler error for {client_id}: {e}")
        finally:
            # Clean up client connection
            self.cleanup_client(client_address)
    
    def process_message(self, message: str, client_address: Tuple[str, int]) -> str:
        """Process incoming message and generate response."""
        message = message.strip().lower()
        
        if message == 'hello':
            return "Hello! TCP connection is working properly."
        elif message == 'time':
            return f"Server time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
        elif message == 'stats':
            return self.get_client_stats(client_address)
        elif message == 'ping':
            return "pong"
        elif message == 'quit':
            return "Goodbye! Connection will be closed."
        elif message.startswith('echo '):
            return f"Echo: {message[5:]}"
        else:
            return f"Unknown command: {message}. Try: hello, time, stats, ping, echo <text>, quit"
    
    def send_message(self, client_socket: socket.socket, message: str):
        """Send message to client and track statistics."""
        try:
            data = message.encode('utf-8')
            client_socket.send(data)
            
            # Update statistics
            for client_info in self.clients.values():
                if client_info['socket'] == client_socket:
                    client_info['bytes_sent'] += len(data)
                    client_info['messages_sent'] += 1
                    break
            
            self.total_bytes_sent += len(data)
            self.logger.debug(f"Sent: {message}")
            print(f"Sent: {message}")
            
        except Exception as e:
            self.logger.error(f"ERROR: Error sending message: {e}")
            print(f"ERROR: Error sending message: {e}")
            raise
    
    def get_client_stats(self, client_address: Tuple[str, int]) -> str:
        """Get statistics for specific client."""
        if client_address not in self.clients:
            return "Client not found"
        
        client_info = self.clients[client_address]
        connected_time = datetime.now() - client_info['connected_at']
        
        stats = {
            'client_address': f"{client_address[0]}:{client_address[1]}",
            'connected_for': str(connected_time).split('.')[0],
            'bytes_sent': client_info['bytes_sent'],
            'bytes_received': client_info['bytes_received'],
            'messages_sent': client_info['messages_sent'],
            'messages_received': client_info['messages_received']
        }
        
        return f"Client Stats: {json.dumps(stats, indent=2)}"
    
    def get_server_stats(self) -> Dict:
        """Get overall server statistics."""
        return {
            'total_connections': self.connection_count,
            'active_connections': len(self.clients),
            'total_bytes_sent': self.total_bytes_sent,
            'total_bytes_received': self.total_bytes_received,
            'uptime': datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        }
    
    def cleanup_client(self, client_address: Tuple[str, int]):
        """Clean up client connection."""
        if client_address in self.clients:
            try:
                self.clients[client_address]['socket'].close()
            except:
                pass
            del self.clients[client_address]
            print(f" Client disconnected: {client_address[0]}:{client_address[1]}")
            print(f" Active connections: {len(self.clients)}")
    
    def stop(self):
        """Stop the server and clean up resources."""
        if not self.running:
            return
            
        self.logger.info("Stopping TCP Server...")
        print("Stopping TCP Server...")
        
        self.running = False
        self.shutdown_event.set()
        
        # Close all client connections
        active_clients = len(self.clients)
        for client_address, client_info in list(self.clients.items()):
            try:
                client_info['socket'].close()
                self.logger.debug(f"Closed connection to {client_address[0]}:{client_address[1]}")
            except Exception as e:
                self.logger.warning(f"WARNING: Error closing client socket: {e}")
        
        self.clients.clear()
        
        # Close server socket
        if self.server_socket:
            try:
                self.server_socket.close()
                self.logger.debug("Server socket closed")
            except Exception as e:
                self.logger.warning(f"WARNING: Error closing server socket: {e}")
        
        # Print final statistics
        uptime = datetime.now() - self.start_time if self.start_time else None
        self.logger.info(f"Server stopped - Active clients: {active_clients}, Uptime: {uptime}")
        print(f"Server stopped - Active clients: {active_clients}")
        if uptime:
            print(f"Uptime: {uptime}")
        print("TCP Server stopped")

def setup_logging():
    """Setup logging configuration"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        handlers=[
            logging.StreamHandler(sys.stdout),
            logging.FileHandler('tcp_server.log', encoding='utf-8')
        ]
    )

def main():
    """Main function to run the TCP server."""
    # Setup logging
    setup_logging()
    
    print("TCP Server - Professional Edition")
    print("=" * 50)
    
    try:
        server = TCPServer()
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
