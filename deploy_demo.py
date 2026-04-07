"""
Demo Deployment Script for AI Legal Consultation System
Deploys and starts all components for demonstration
"""

import os
import sys
import subprocess
import asyncio
import time
import signal
from pathlib import Path
import logging
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

class DemoDeployment:
    """Demo Deployment Manager"""
    
    def __init__(self):
        self.project_root = Path(__file__).parent
        self.processes = {}
        self.deployment_log = []
        
        # Component configurations
        self.components = {
            "backend": {
                "path": self.project_root / "backend_api",
                "command": [sys.executable, "main.py"],
                "port": 8000,
                "health_url": "http://localhost:8000/health"
            },
            "admin_panel": {
                "path": self.project_root / "admin_dashboard",
                "command": ["npm", "start"],
                "port": 3000,
                "health_url": "http://localhost:3000"
            },
            "mcp_server": {
                "path": self.project_root,
                "command": [sys.executable, "mcp_server.py"],
                "port": 8001,
                "health_url": "http://localhost:8001/health"
            }
        }
    
    def log_deployment(self, message: str, level: str = "INFO"):
        """Log deployment message"""
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {level}: {message}"
        self.deployment_log.append(log_entry)
        logger.info(message)
    
    def check_prerequisites(self) -> bool:
        """Check system prerequisites"""
        self.log_deployment("Checking system prerequisites...")
        
        prerequisites = {
            "python": "python --version",
            "node": "node --version",
            "npm": "npm --version"
        }
        
        for tool, command in prerequisites.items():
            try:
                result = subprocess.run(command, shell=True, capture_output=True, text=True)
                if result.returncode == 0:
                    self.log_deployment(f"  {tool}: {result.stdout.strip()}")
                else:
                    self.log_deployment(f"  {tool}: Not found", "ERROR")
                    return False
            except Exception as e:
                self.log_deployment(f"  {tool}: Error checking - {str(e)}", "ERROR")
                return False
        
        # Check required directories
        required_dirs = [
            "backend_api",
            "admin_dashboard", 
            "mobile_app_citizen",
            "skills",
            "storage"
        ]
        
        for dir_name in required_dirs:
            dir_path = self.project_root / dir_name
            if dir_path.exists():
                self.log_deployment(f"  Directory {dir_name}: OK")
            else:
                self.log_deployment(f"  Directory {dir_name}: Missing", "ERROR")
                return False
        
        self.log_deployment("Prerequisites check completed")
        return True
    
    def install_dependencies(self) -> bool:
        """Install required dependencies"""
        self.log_deployment("Installing dependencies...")
        
        # Python dependencies
        python_requirements = [
            "fastapi",
            "uvicorn", 
            "chromadb",
            "ollama",
            "langchain",
            "beautifulsoup4",
            "aiohttp",
            "pypdf2",
            "pyttsx3",
            "opencv-python",
            "pillow",
            "numpy"
        ]
        
        self.log_deployment("Installing Python dependencies...")
        for package in python_requirements:
            try:
                result = subprocess.run([
                    sys.executable, "-m", "pip", "install", package
                ], capture_output=True, text=True)
                
                if result.returncode == 0:
                    self.log_deployment(f"  {package}: Installed")
                else:
                    self.log_deployment(f"  {package}: Failed - {result.stderr}", "WARNING")
            except Exception as e:
                self.log_deployment(f"  {package}: Error - {str(e)}", "WARNING")
        
        # Node.js dependencies for admin panel
        admin_panel_path = self.project_root / "admin_dashboard"
        if admin_panel_path.exists():
            self.log_deployment("Installing Node.js dependencies for admin panel...")
            try:
                os.chdir(admin_panel_path)
                result = subprocess.run(["npm", "install"], capture_output=True, text=True)
                if result.returncode == 0:
                    self.log_deployment("  Admin panel dependencies: Installed")
                else:
                    self.log_deployment(f"  Admin panel dependencies: Failed - {result.stderr}", "WARNING")
            except Exception as e:
                self.log_deployment(f"  Admin panel dependencies: Error - {str(e)}", "WARNING")
        
        # Flutter dependencies for mobile app
        mobile_app_path = self.project_root / "mobile_app_citizen"
        if mobile_app_path.exists():
            self.log_deployment("Installing Flutter dependencies...")
            try:
                os.chdir(mobile_app_path)
                result = subprocess.run(["flutter", "pub", "get"], capture_output=True, text=True)
                if result.returncode == 0:
                    self.log_deployment("  Flutter dependencies: Installed")
                else:
                    self.log_deployment(f"  Flutter dependencies: Failed - {result.stderr}", "WARNING")
            except Exception as e:
                self.log_deployment(f"  Flutter dependencies: Error - {str(e)}", "WARNING")
        
        return True
    
    def setup_storage_directories(self):
        """Create necessary storage directories"""
        self.log_deployment("Setting up storage directories...")
        
        storage_dirs = [
            "storage/pdf_laws",
            "storage/vector_index", 
            "storage/government_data",
            "storage/mc_outputs",
            "storage/cache"
        ]
        
        for dir_path in storage_dirs:
            full_path = self.project_root / dir_path
            full_path.mkdir(parents=True, exist_ok=True)
            self.log_deployment(f"  Created: {dir_path}")
    
    def start_component(self, component_name: str) -> bool:
        """Start a component"""
        if component_name not in self.components:
            self.log_deployment(f"Unknown component: {component_name}", "ERROR")
            return False
        
        component = self.components[component_name]
        
        self.log_deployment(f"Starting {component_name}...")
        
        try:
            # Change to component directory
            original_cwd = os.getcwd()
            os.chdir(component["path"])
            
            # Start the process
            process = subprocess.Popen(
                component["command"],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True
            )
            
            self.processes[component_name] = process
            
            # Wait a bit for startup
            time.sleep(3)
            
            # Check if process is still running
            if process.poll() is None:
                self.log_deployment(f"  {component_name}: Started (PID: {process.pid})")
                return True
            else:
                stdout, stderr = process.communicate()
                self.log_deployment(f"  {component_name}: Failed to start", "ERROR")
                self.log_deployment(f"  stdout: {stdout}", "ERROR")
                self.log_deployment(f"  stderr: {stderr}", "ERROR")
                return False
                
        except Exception as e:
            self.log_deployment(f"  {component_name}: Error - {str(e)}", "ERROR")
            return False
        finally:
            os.chdir(original_cwd)
    
    def check_component_health(self, component_name: str) -> bool:
        """Check component health"""
        if component_name not in self.components:
            return False
        
        component = self.components[component_name]
        
        try:
            import requests
            response = requests.get(component["health_url"], timeout=5)
            return response.status_code == 200
        except:
            return False
    
    def stop_component(self, component_name: str):
        """Stop a component"""
        if component_name in self.processes:
            process = self.processes[component_name]
            try:
                process.terminate()
                process.wait(timeout=5)
                self.log_deployment(f"  {component_name}: Stopped")
            except subprocess.TimeoutExpired:
                process.kill()
                self.log_deployment(f"  {component_name}: Force killed")
            except Exception as e:
                self.log_deployment(f"  {component_name}: Error stopping - {str(e)}", "ERROR")
            finally:
                del self.processes[component_name]
    
    def stop_all_components(self):
        """Stop all running components"""
        self.log_deployment("Stopping all components...")
        
        for component_name in list(self.processes.keys()):
            self.stop_component(component_name)
    
    def generate_demo_data(self):
        """Generate demo data for testing"""
        self.log_deployment("Generating demo data...")
        
        # Create sample legal document
        sample_doc_path = self.project_root / "storage" / "pdf_laws" / "sample_law.txt"
        
        sample_content = """
LUÂT XÂY DÛNG
        
CÔNG HÒA XÃ HÔI CHÚ NGHIA VIÊT NAM
Ðôc lâp - Tû do - Hành phúc

*Luât này quy dênh vê xây dûng; quy hoach xây dûng; quân lây xây dûng; kinh doanh xây dûng; chât lûâng xây dûng công trình; an toàn lao dông, an toàn trong xây dûng; và quân lý nhà nûôc vê xây dûng.*

**Diêu 1: Phâm vi áp dûng**

1. Luât này áp dûng dên các hoat dông xây dûng mói, sûa chûa, bô dî?ng công trình; các hoat dông quan lý nhà nûôc trong xây dûng trên lãnh thû? Viêt Nam.

2. Các công trình xây dûng dâng quy dênh trong Luât này bao gôm:
   a) Công trình xây dûng nhà û riêng;
   b) Công trình xây dûng nhà û chung;
   c) Công trình công công;
   d) Công trình công nghiê?p;
   d) Công trình nông nghiê?p;
   e) Công trình giao thông;
   g) Công trình thu?y;
   h) Công trình khác.

**Diêu 2: Nguyên tâc xây dûng**

1. Xây dûng phâi tuân thu quy hoach xây dûng, quy dênh chi tiêt quy hoach xây dûng dã du?c thâu du?ng.
2. Xây dûng phâi tuân thu các tiêu chuân, quy chuân k thuât xây dûng, tiêu chuân áp dûng công trình xây dûng.
3. Xây dûng phâi dû?ng an toàn, bû? vû? môi trû?ng, phù h.p vôi quy hoach, quy dênh.

---
UBND Phùòng Thù Ðùc, Quân 9, TP.HCM
Ngày 7 tháng 4 nâm 2026
        """
        
        try:
            with open(sample_doc_path, 'w', encoding='utf-8') as f:
                f.write(sample_content)
            self.log_deployment(f"  Created sample document: {sample_doc_path}")
        except Exception as e:
            self.log_deployment(f"  Error creating sample document: {str(e)}", "ERROR")
    
    def run_demo(self):
        """Run the complete demo deployment"""
        self.log_deployment("=== AI Legal Consultation System Demo Deployment ===")
        
        try:
            # Check prerequisites
            if not self.check_prerequisites():
                self.log_deployment("Prerequisites check failed. Aborting.", "ERROR")
                return False
            
            # Install dependencies
            if not self.install_dependencies():
                self.log_deployment("Dependency installation failed. Continuing anyway...", "WARNING")
            
            # Setup storage
            self.setup_storage_directories()
            
            # Generate demo data
            self.generate_demo_data()
            
            # Start components
            self.log_deployment("Starting system components...")
            
            # Start MCP Server first
            if not self.start_component("mcp_server"):
                self.log_deployment("Failed to start MCP Server", "ERROR")
                return False
            
            # Start Backend API
            if not self.start_component("backend"):
                self.log_deployment("Failed to start Backend API", "ERROR")
                return False
            
            # Start Admin Panel
            if not self.start_component("admin_panel"):
                self.log_deployment("Failed to start Admin Panel", "ERROR")
                return False
            
            # Wait for services to be ready
            self.log_deployment("Waiting for services to be ready...")
            time.sleep(10)
            
            # Check health of all components
            self.log_deployment("Checking component health...")
            all_healthy = True
            
            for component_name in self.components.keys():
                if self.check_component_health(component_name):
                    self.log_deployment(f"  {component_name}: Healthy")
                else:
                    self.log_deployment(f"  {component_name}: Unhealthy", "WARNING")
                    all_healthy = False
            
            # Display deployment summary
            self.log_deployment("=== Demo Deployment Summary ===")
            self.log_deployment("System Components:")
            
            for component_name, component in self.components.items():
                status = "Running" if component_name in self.processes else "Stopped"
                port = component.get("port", "N/A")
                self.log_deployment(f"  {component_name}: {status} (Port: {port})")
            
            self.log_deployment("Access URLs:")
            self.log_deployment("  Backend API: http://localhost:8000")
            self.log_deployment("  Admin Panel: http://localhost:3000")
            self.log_deployment("  MCP Server: http://localhost:8001")
            self.log_deployment("  API Docs: http://localhost:8000/docs")
            
            self.log_deployment("Demo Features:")
            self.log_deployment("  - Upload legal documents via Admin Panel")
            self.log_deployment("  - Ask legal questions via API")
            self.log_deployment("  - View MC responses with video generation")
            self.log_deployment("  - Vietnamese font compliance (Times New Roman)")
            self.log_deployment("  - Government branding for Phùòng Thù Ðùc")
            
            return True
            
        except KeyboardInterrupt:
            self.log_deployment("Demo deployment interrupted by user")
            return False
        except Exception as e:
            self.log_deployment(f"Demo deployment failed: {str(e)}", "ERROR")
            return False
        finally:
            # Cleanup on exit
            self.log_deployment("Cleaning up...")
            self.stop_all_components()
    
    def save_deployment_log(self):
        """Save deployment log to file"""
        log_file = self.project_root / "demo_deployment.log"
        try:
            with open(log_file, 'w', encoding='utf-8') as f:
                f.write("\n".join(self.deployment_log))
            self.log_deployment(f"Deployment log saved to: {log_file}")
        except Exception as e:
            self.log_deployment(f"Error saving deployment log: {str(e)}", "ERROR")

def signal_handler(signum, frame):
    """Handle interrupt signals"""
    print("\nReceived interrupt signal. Shutting down demo...")
    sys.exit(0)

def main():
    """Main demo deployment function"""
    # Set up signal handlers
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    # Create and run demo deployment
    demo = DemoDeployment()
    
    try:
        success = demo.run_demo()
        
        if success:
            print("\n" + "="*60)
            print("DEMO DEPLOYMENT SUCCESSFUL!")
            print("="*60)
            print("\nTo test the system:")
            print("1. Open Admin Panel: http://localhost:3000")
            print("2. Upload a legal document")
            print("3. Test API: curl -X POST http://localhost:8000/ask-question -H 'Content-Type: application/json' -d '{\"question\":\"Quy trình xin phép xây nhà?\"}'")
            print("4. Check API docs: http://localhost:8000/docs")
            print("\nPress Ctrl+C to stop all services")
            
            # Keep running until interrupted
            try:
                while True:
                    time.sleep(1)
            except KeyboardInterrupt:
                print("\nStopping demo...")
        else:
            print("\n" + "="*60)
            print("DEMO DEPLOYMENT FAILED!")
            print("="*60)
            sys.exit(1)
            
    finally:
        demo.save_deployment_log()

if __name__ == "__main__":
    main()
