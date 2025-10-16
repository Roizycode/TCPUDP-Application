@echo off
setlocal enabledelayedexpansion
title TCP/UDP Network Protocol Analyzer - Professional Edition
color 0B

:: Set console window size and position
mode con cols=100 lines=35

:: Clear screen and display professional header
cls
echo.
echo ================================================================================
echo                           TCP/UDP NETWORK PROTOCOL ANALYZER
echo                              Professional Edition v2.0
echo ================================================================================
echo.
echo  [*] Advanced Network Protocol Demonstration and Analysis Tool
echo  [*] Real-time packet capture and analysis with Wireshark integration
echo  [*] Educational tool for understanding TCP/UDP protocols
echo.
echo ================================================================================
echo.

:: Check system requirements
call :check_requirements
if errorlevel 1 goto :error_exit

:main_menu
echo.
echo  [MAIN MENU]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  1. [CAPTURE] Start Wireshark Packet Capture
echo  2. [DEMO]    Run Complete Protocol Demo
echo  3. [TEST]    Individual Component Testing
echo  4. [PERF]    Performance Analysis
echo  5. [CONFIG]  Configuration Settings
echo  6. [HELP]    Help Documentation
echo  7. [EXIT]    Exit Application
echo.
set /p choice="  Enter your choice (1-7): "

if "%choice%"=="1" goto start_wireshark
if "%choice%"=="2" goto run_complete_demo
if "%choice%"=="3" goto component_testing
if "%choice%"=="4" goto performance_analysis
if "%choice%"=="5" goto configuration_settings
if "%choice%"=="6" goto help_documentation
if "%choice%"=="7" goto exit_application
echo.
echo  [ERROR] Invalid choice. Please select a number between 1-7.
echo.
goto main_menu

:start_wireshark
echo.
echo  [WIRESHARK PACKET CAPTURE SETUP]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  [*] Searching for Wireshark installation...
call :find_wireshark
if errorlevel 1 goto :wireshark_not_found

echo  [OK] Wireshark found at: !WIRESHARK_PATH!
echo.
echo  [INSTRUCTIONS] CAPTURE SETUP:
echo  --------------------------------------------------------------------------------------------------------
echo  1. Select "Npcap Loopback Adapter" or "Loopback: lo0" interface
echo  2. Click "Start" to begin packet capture
echo  3. Apply filter: tcp.port == 8888 or udp.port == 8889
echo  4. Return to this menu and select option 2 to run the demo
echo.
echo  [TROUBLESHOOTING] If no packets show up:
echo  - Make sure you selected LOOPBACK interface (not Wi-Fi/Ethernet)
echo  - Try alternative filters: port 8888 or port 8889
echo  - Run Wireshark as Administrator (right-click → Run as administrator)
echo  - Check Windows Firewall settings
echo  - Verify Npcap is installed with "WinPcap API-compatible Mode"
echo.
echo  [*] Starting Wireshark...
start "" "!WIRESHARK_PATH!"
echo.
echo  [OK] Wireshark launched successfully!
echo.
echo  [*] Return to this menu and select option 2 to run the demo
echo.
pause
goto main_menu

:run_complete_demo
echo.
echo  [COMPLETE PROTOCOL DEMONSTRATION]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  [*] This will run both TCP and UDP demonstrations
echo  [*] Make sure Wireshark is running and capturing packets
echo  [*] Press Ctrl+C to stop the demo at any time
echo.
pause
echo.
echo  [*] Starting TCP Server...
start /min /b cmd /c "python tcp_server.py" >nul 2>&1
timeout /t 2 /nobreak >nul
echo  [*] Starting UDP Server...
start /min /b cmd /c "python udp_server.py" >nul 2>&1
timeout /t 2 /nobreak >nul
echo  [*] Running TCP Client Demo...
python tcp_client.py demo
echo.
echo  [*] Running UDP Client Demo...
python udp_client.py demo
echo.
echo  [OK] Complete demonstration finished!
echo  [*] Check Wireshark for captured packets
echo.
pause
goto main_menu

:component_testing
echo.
echo  [INDIVIDUAL COMPONENT TESTING]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  1. [TCP] Test TCP Server Only
echo  2. [UDP] Test UDP Server Only
echo  3. [BOTH] Test Both Servers
echo  4. [BACK] Return to Main Menu
echo.
set /p test_choice="  Select test (1-4): "

if "%test_choice%"=="1" goto test_tcp
if "%test_choice%"=="2" goto test_udp
if "%test_choice%"=="3" goto test_both
if "%test_choice%"=="4" goto main_menu
echo  [ERROR] Invalid choice.
goto component_testing

:test_tcp
echo.
echo  [TCP SERVER TEST]
echo  --------------------------------------------------------------------------------------------------------
echo  [*] Starting TCP Server...
start /min /b cmd /c "python tcp_server.py" >nul 2>&1
timeout /t 2 /nobreak >nul
echo  [*] Starting TCP Client...
python tcp_client.py demo
echo  [OK] TCP test completed!
pause
goto main_menu

:test_udp
echo.
echo  [UDP SERVER TEST]
echo  --------------------------------------------------------------------------------------------------------
echo  [*] Starting UDP Server...
start /min /b cmd /c "python udp_server.py" >nul 2>&1
timeout /t 2 /nobreak >nul
echo  [*] Starting UDP Client...
python udp_client.py demo
echo  [OK] UDP test completed!
pause
goto main_menu

:test_both
echo.
echo  [BOTH SERVERS TEST]
echo  --------------------------------------------------------------------------------------------------------
echo  [*] Starting both servers...
start /min /b cmd /c "python tcp_server.py" >nul 2>&1
start /min /b cmd /c "python udp_server.py" >nul 2>&1
timeout /t 3 /nobreak >nul
echo  [*] Testing TCP...
python tcp_client.py demo
echo  [*] Testing UDP...
python udp_client.py demo
echo  [OK] Both servers test completed!
pause
goto main_menu

:performance_analysis
echo.
echo  [PERFORMANCE ANALYSIS]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  [*] This will run performance tests for both TCP and UDP
echo  [*] Make sure Wireshark is capturing for analysis
echo.
pause
echo.
echo  [*] Starting servers...
start /min /b cmd /c "python tcp_server.py" >nul 2>&1
start /min /b cmd /c "python udp_server.py" >nul 2>&1
timeout /t 3 /nobreak >nul
echo  [*] Running TCP performance test...
python tcp_client.py demo
echo  [*] Running UDP performance test...
python udp_client.py perf
echo  [OK] Performance analysis completed!
echo  [*] Check Wireshark for detailed packet analysis
pause
goto main_menu

:configuration_settings
echo.
echo  [CONFIGURATION SETTINGS]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  Current Configuration:
echo  - TCP Port: 8888
echo  - UDP Port: 8889
echo  - Host: localhost (127.0.0.1)
echo.
echo  [*] Configuration is optimized for Wireshark analysis
echo  [*] No changes needed for basic operation
echo.
pause
goto main_menu

:help_documentation
echo.
echo  [HELP & DOCUMENTATION]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  [QUICK START GUIDE]
echo  1. Start Wireshark (Option 1)
echo  2. Select Loopback interface
echo  3. Apply filter: tcp.port == 8888 or udp.port == 8889
echo  4. Start capturing
echo  5. Run demo (Option 2)
echo.
echo  [WIRESHARK FILTERS]
echo  - TCP only: tcp.port == 8888
echo  - UDP only: udp.port == 8889
echo  - Both: tcp.port == 8888 or udp.port == 8889
echo  - Alternative: port 8888 or port 8889
echo.
echo  [TROUBLESHOOTING]
echo  - No packets: Check interface selection (use Loopback)
echo  - Permission error: Run as Administrator
echo  - Port in use: Check for running servers
echo.
echo  [FILES]
echo  - README.md: Complete documentation
echo  - WIRESHARK_LAB_GUIDE.md: Detailed analysis guide
echo.
pause
goto main_menu

:exit_application
echo.
echo  [EXIT APPLICATION]
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  [*] Stopping all running servers...
taskkill /f /im python.exe >nul 2>&1
echo  [OK] All processes stopped
echo.
echo  Thank you for using TCP/UDP Network Protocol Analyzer!
echo  Educational tool for understanding network protocols
echo.
pause
exit /b 0

:: ============================================================================
:: HELPER FUNCTIONS
:: ============================================================================

:check_requirements
echo  [*] Checking system requirements...
echo.

:: Check Python installation
python --version >nul 2>&1
if errorlevel 1 (
    echo  [ERROR] Python is not installed or not in PATH
    echo  [*] Please install Python 3.7+ from https://www.python.org/downloads/
    goto :error_exit
) else (
    for /f "tokens=2" %%i in ('python --version 2^>^&1') do set PYTHON_VERSION=%%i
    echo  [OK] Python !PYTHON_VERSION! found
)

:: Check if required Python files exist
if not exist "demo.py" (
    echo  [ERROR] demo.py not found in current directory
    goto :error_exit
)
if not exist "tcp_server.py" (
    echo  [ERROR] tcp_server.py not found in current directory
    goto :error_exit
)
if not exist "tcp_client.py" (
    echo  [ERROR] tcp_client.py not found in current directory
    goto :error_exit
)
if not exist "udp_server.py" (
    echo  [ERROR] udp_server.py not found in current directory
    goto :error_exit
)
if not exist "udp_client.py" (
    echo  [ERROR] udp_client.py not found in current directory
    goto :error_exit
)

echo  [OK] All required Python files found
echo  [OK] System requirements check passed
echo.
exit /b 0

:find_wireshark
set "WIRESHARK_PATH="

:: Check common installation paths
if exist "C:\Program Files\Wireshark\wireshark.exe" (
    set "WIRESHARK_PATH=C:\Program Files\Wireshark\wireshark.exe"
    goto :wireshark_found
)
if exist "C:\Program Files (x86)\Wireshark\wireshark.exe" (
    set "WIRESHARK_PATH=C:\Program Files (x86)\Wireshark\wireshark.exe"
    goto :wireshark_found
)
if exist "%LOCALAPPDATA%\Programs\Wireshark\wireshark.exe" (
    set "WIRESHARK_PATH=%LOCALAPPDATA%\Programs\Wireshark\wireshark.exe"
    goto :wireshark_found
)

:: Wireshark not found
echo  [ERROR] Wireshark not found in common installation paths
echo  [*] Please install Wireshark from https://www.wireshark.org/download.html
echo  [*] Or manually specify the path to wireshark.exe
exit /b 1

:wireshark_found
exit /b 0

:wireshark_not_found
echo.
echo  [ERROR] WIRESHARK NOT FOUND
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  Wireshark is required for packet capture and analysis.
echo  Please install Wireshark from: https://www.wireshark.org/download.html
echo.
echo  After installation, restart this application.
echo.
pause
goto main_menu

:error_exit
echo.
echo  [ERROR] SYSTEM REQUIREMENTS NOT MET
echo  --------------------------------------------------------------------------------------------------------
echo.
echo  Please resolve the issues above and restart the application.
echo.
pause
exit /b 1
