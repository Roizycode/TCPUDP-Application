#!/usr/bin/env python3
"""
TCP Client Implementation - Professional Edition
Demonstrates TCP connection establishment, data transfer, and connection termination.
Enhanced with better error handling, logging, and professional structure.
"""

import socket
import time
import json
import logging
import sys
from datetime import datetime
from typing import Optional, Dict, List
from contextlib import contextmanager

class TCPClient:
    def __init__(self, host: str = 'localhost', port: int = 8888):
        self.host = host
        self.port = port
        self.socket: Optional[socket.socket] = None
        self.connected = False
        self.connection_start_time = None
        self.bytes_sent = 0
        self.bytes_received = 0
        self.messages_sent = 0
        self.messages_received = 0
        self.connection_attempts = 0
        self.max_retries = 3
        
        # Setup logging
        self.logger = logging.getLogger(f'TCPClient-{port}')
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
        """Establish TCP connection to server."""
        self.connection_attempts += 1
        self.logger.info(f"Connection attempt {self.connection_attempts} to {self.host}:{self.port}")
        
        try:
            with self._socket_context():
                # Create TCP socket
                self.socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
                
                # Set socket timeout
                self.socket.settimeout(10.0)
                
                print(f"Attempting to connect to {self.host}:{self.port}")
                print(f"This will trigger TCP 3-way handshake in Wireshark")
                
                # Connect to server (triggers 3-way handshake)
                start_time = time.time()
                self.socket.connect((self.host, self.port))
                connection_time = time.time() - start_time
                
                self.connected = True
                self.connection_start_time = datetime.now()
                
                self.logger.info(f"Connected successfully in {connection_time:.3f}s")
                print(f"SUCCESS: Connected successfully!")
                print(f"Connection time: {connection_time:.3f} seconds")
                print(f"Connected at: {self.connection_start_time.strftime('%H:%M:%S')}")
                print("=" * 50)
                
                return True
                
        except socket.timeout:
            self.logger.warning(f"Connection timeout - server not responding")
            print(f"ERROR: Connection timeout - server not responding")
            return False
        except ConnectionRefusedError:
            self.logger.error(f"Connection refused - server not running on {self.host}:{self.port}")
            print(f"ERROR: Connection refused - server not running on {self.host}:{self.port}")
            return False
        except ConnectionResetError as e:
            self.logger.error(f"Connection reset by server: {e}")
            print(f"ERROR: Connection reset by server: {e}")
            return False
        except ConnectionAbortedError as e:
            self.logger.error(f"Connection aborted: {e}")
            print(f"ERROR: Connection aborted: {e}")
            return False
        except Exception as e:
            self.logger.error(f"ERROR: Connection error: {e}")
            print(f"ERROR: Connection error: {e}")
            return False
    
    def send_message(self, message: str) -> Optional[str]:
        """Send message to server and receive response."""
        if not self.connected or not self.socket:
            self.logger.error("ERROR: Not connected to server")
            print("ERROR: Not connected to server")
            return None
        
        try:
            with self._socket_context():
                # Encode and send message
                data = message.encode('utf-8')
                self.socket.send(data)
                self.bytes_sent += len(data)
                self.messages_sent += 1
                
                self.logger.debug(f"Sent: {message}")
                print(f"Sent: {message}")
                
                # Receive response
                response_data = self.socket.recv(1024)
                if not response_data:
                    self.logger.warning("WARNING: Server closed connection")
                    print("ERROR: Server closed connection")
                    self.connected = False
                    return None
                
                try:
                    response = response_data.decode('utf-8')
                except UnicodeDecodeError as e:
                    self.logger.error(f"ERROR: Invalid UTF-8 response: {e}")
                    print(f"ERROR: Invalid UTF-8 response from server")
                    return None
                
                self.bytes_received += len(response_data)
                self.messages_received += 1
                
                self.logger.debug(f"Received: {response}")
                print(f"Received: {response}")
                return response
                
        except socket.timeout:
            self.logger.warning("Request timeout")
            print("Request timeout")
            return None
        except ConnectionResetError:
            self.logger.warning("Connection reset by server")
            print("Connection reset by server")
            self.connected = False
            return None
        except Exception as e:
            self.logger.error(f"ERROR: Communication error: {e}")
            print(f"ERROR: Communication error: {e}")
            return None
    
    def interactive_mode(self):
        """Run interactive client mode."""
        if not self.connected:
            print(" Not connected to server")
            return
        
        print("\n Interactive Mode - Type commands or 'help' for options")
        print(" Commands: hello, time, stats, ping, echo <text>, quit")
        print("-" * 50)
        
        while self.connected:
            try:
                # Get user input
                message = input("Client> ").strip()
                
                if not message:
                    continue
                
                # Send message and get response
                response = self.send_message(message)
                
                # Check for quit command
                if message.lower() == 'quit':
                    print(" Disconnecting...")
                    break
                
                if response is None:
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
            print(" Not connected to server")
            return
        
        print("\n Running TCP Demo Mode")
        print("=" * 50)
        
        # Demo messages
        demo_messages = [
            "hello",
            "time",
            "ping",
            "echo This is a test message",
            "stats",
            "quit"
        ]
        
        for i, message in enumerate(demo_messages, 1):
            print(f"\n--- Demo Step {i} ---")
            print(f" Sending: {message}")
            
            response = self.send_message(message)
            
            if response is None:
                print(" Demo stopped due to connection error")
                break
            
            # Check if this was the quit command
            if message.strip().lower() == 'quit':
                print(" Quit command sent - connection will be closed")
                self.connected = False  # Mark as disconnected
                break
            
            # Small delay between messages
            time.sleep(1)
    
    def get_stats(self) -> Dict:
        """Get client statistics."""
        if not self.connection_start_time:
            return {"error": "Not connected"}
        
        uptime = datetime.now() - self.connection_start_time
        
        return {
            "host": f"{self.host}:{self.port}",
            "connected": self.connected,
            "uptime": str(uptime).split('.')[0],
            "bytes_sent": self.bytes_sent,
            "bytes_received": self.bytes_received,
            "messages_sent": self.messages_sent,
            "messages_received": self.messages_received,
            "connection_start": self.connection_start_time.strftime('%H:%M:%S')
        }
    
    def disconnect(self):
        """Disconnect from server."""
        if self.socket and self.connected:
            try:
                # Send quit message only if we haven't already sent it
                if self.connected:
                    self.send_message("quit")
            except:
                pass
            
            # Close socket (triggers connection termination)
            self.socket.close()
            self.connected = False
            
            print(" Disconnected from server")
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
            logging.FileHandler('tcp_client.log', encoding='utf-8')
        ]
    )

def main():
    """Main function to run the TCP client."""
    # Setup logging
    setup_logging()
    
    print("TCP Client - Professional Edition")
    print("=" * 50)
    
    # Parse command line arguments
    host = 'localhost'
    port = 8888
    mode = 'interactive'
    
    if len(sys.argv) > 1:
        if sys.argv[1] == 'demo':
            mode = 'demo'
        elif sys.argv[1] == 'interactive':
            mode = 'interactive'
        else:
            print("ERROR: Usage: python tcp_client.py [demo|interactive]")
            return
    
    try:
        # Create and connect client
        client = TCPClient(host, port)
        
        if not client.connect():
            print("ERROR: Failed to connect to server")
            return
        
        if mode == 'demo':
            client.demo_mode()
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
