#!/usr/bin/env python3
"""
FastAPI + React Application Starter Script
This script starts both backend and frontend servers concurrently
Compatible with Windows, Mac, and Linux
"""

import os
import sys
import subprocess
import time
import signal
import platform
from pathlib import Path


class ApplicationStarter:
    def __init__(self):
        self.backend_process = None
        self.frontend_process = None
        self.root_dir = Path(__file__).parent.absolute()
        self.backend_dir = self.root_dir / "backend"
        self.frontend_dir = self.root_dir / "frontend"
        self.logs_dir = self.root_dir / "logs"
        self.os_type = platform.system()

    def print_header(self):
        """Print application header"""
        print("\n" + "=" * 50)
        print("FastAPI + React Application Starter")
        print("=" * 50 + "\n")

    def check_directories(self):
        """Check if required directories exist"""
        if not self.backend_dir.exists():
            print("[ERROR] backend directory not found")
            sys.exit(1)
        if not self.frontend_dir.exists():
            print("[ERROR] frontend directory not found")
            sys.exit(1)

    def setup_venv(self):
        """Create and setup Python virtual environment"""
        venv_dir = self.root_dir / "env"
        if not venv_dir.exists():
            print("[INFO] Creating Python virtual environment...")
            subprocess.run(
                [sys.executable, "-m", "venv", str(venv_dir)],
                check=True
            )

    def install_backend_deps(self):
        """Install backend dependencies"""
        print("[INFO] Installing backend dependencies...")
        venv_bin = "Scripts" if self.os_type == "Windows" else "bin"
        pip_path = self.root_dir / "env" / venv_bin / ("pip.exe" if self.os_type == "Windows" else "pip")
        
        subprocess.run(
            [str(pip_path), "install", "-q", "-r", str(self.backend_dir / "requirements.txt")],
            check=False
        )

    def start_backend(self):
        """Start FastAPI backend server"""
        print("[STARTING] FastAPI Backend on http://localhost:8000")
        
        venv_bin = "Scripts" if self.os_type == "Windows" else "bin"
        python_path = self.root_dir / "env" / venv_bin / ("python.exe" if self.os_type == "Windows" else "python")
        
        # Create logs directory
        self.logs_dir.mkdir(exist_ok=True)
        log_file = self.logs_dir / "backend.log"
        
        try:
            with open(log_file, "w") as log:
                self.backend_process = subprocess.Popen(
                    [str(python_path), str(self.backend_dir / "main.py")],
                    cwd=str(self.backend_dir),
                    stdout=log,
                    stderr=subprocess.STDOUT
                )
            print(f"[PID: {self.backend_process.pid}] Backend started")
            time.sleep(2)  # Wait for backend to initialize
            return True
        except Exception as e:
            print(f"[ERROR] Failed to start backend: {e}")
            return False

    def start_frontend(self):
        """Start React frontend development server"""
        print("[STARTING] React Frontend on http://localhost:5173")
        
        # Create logs directory
        self.logs_dir.mkdir(exist_ok=True)
        log_file = self.logs_dir / "frontend.log"
        
        try:
            with open(log_file, "w") as log:
                # First install npm dependencies if needed
                subprocess.run(
                    ["npm", "install", "--silent"],
                    cwd=str(self.frontend_dir),
                    stdout=subprocess.DEVNULL,
                    stderr=subprocess.DEVNULL,
                    check=False
                )
                
                # Then start dev server
                self.frontend_process = subprocess.Popen(
                    ["npm", "run", "dev"],
                    cwd=str(self.frontend_dir),
                    stdout=log,
                    stderr=subprocess.STDOUT
                )
            print(f"[PID: {self.frontend_process.pid}] Frontend started")
            return True
        except Exception as e:
            print(f"[ERROR] Failed to start frontend: {e}")
            return False

    def print_info(self):
        """Print application information"""
        print("\n" + "=" * 50)
        print("Application Started Successfully!")
        print("=" * 50 + "\n")
        print("Backend API:  http://localhost:8000")
        print("API Docs:     http://localhost:8000/docs")
        print("Frontend:     http://localhost:5173\n")
        
        if self.backend_process:
            print(f"Backend PID:  {self.backend_process.pid}")
        if self.frontend_process:
            print(f"Frontend PID: {self.frontend_process.pid}\n")
        
        if self.logs_dir.exists():
            print("View logs:")
            print(f"  Backend:  tail -f {self.logs_dir / 'backend.log'}")
            print(f"  Frontend: tail -f {self.logs_dir / 'frontend.log'}\n")
        
        print("Press Ctrl+C to stop all servers")
        print("=" * 50 + "\n")

    def signal_handler(self, signum, frame):
        """Handle interrupt signal"""
        print("\n\n[INFO] Shutting down servers...")
        self.stop_servers()
        sys.exit(0)

    def stop_servers(self):
        """Stop both backend and frontend servers"""
        if self.backend_process:
            print(f"[INFO] Stopping backend (PID: {self.backend_process.pid})")
            try:
                if self.os_type == "Windows":
                    self.backend_process.terminate()
                else:
                    os.kill(self.backend_process.pid, signal.SIGTERM)
                self.backend_process.wait(timeout=5)
            except Exception as e:
                print(f"[WARN] Error stopping backend: {e}")

        if self.frontend_process:
            print(f"[INFO] Stopping frontend (PID: {self.frontend_process.pid})")
            try:
                if self.os_type == "Windows":
                    self.frontend_process.terminate()
                else:
                    os.kill(self.frontend_process.pid, signal.SIGTERM)
                self.frontend_process.wait(timeout=5)
            except Exception as e:
                print(f"[WARN] Error stopping frontend: {e}")

    def run(self):
        """Main execution method"""
        try:
            self.print_header()
            self.check_directories()
            self.setup_venv()
            self.install_backend_deps()
            
            print("\n[INFO] Starting services...\n")
            
            if not self.start_backend():
                sys.exit(1)
            
            if not self.start_frontend():
                self.stop_servers()
                sys.exit(1)
            
            self.print_info()
            
            # Register signal handlers
            signal.signal(signal.SIGINT, self.signal_handler)
            if self.os_type != "Windows":
                signal.signal(signal.SIGTERM, self.signal_handler)
            
            # Keep the script running and monitor processes
            while True:
                # Check if processes are still running
                if self.backend_process and self.backend_process.poll() is not None:
                    print("[WARN] Backend process exited unexpectedly")
                
                if self.frontend_process and self.frontend_process.poll() is not None:
                    print("[WARN] Frontend process exited unexpectedly")
                
                time.sleep(1)
                
        except KeyboardInterrupt:
            print("\n[INFO] Interrupted by user")
            self.stop_servers()
            sys.exit(0)
        except Exception as e:
            print(f"[ERROR] An error occurred: {e}")
            self.stop_servers()
            sys.exit(1)


if __name__ == "__main__":
    starter = ApplicationStarter()
    starter.run()
