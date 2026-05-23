# -*- coding: utf-8 -*-
import subprocess
import time
from pathlib import Path
from src.config.settings import ADB_PORT

class ADBController:
    def __init__(self, adb_path=r"C:\Program Files\BlueStacks_nxt\HD-Adb.exe", ip="127.0.0.1", port=5685):
        self.adb_path = adb_path
        self.ip = ip
        self.port = port
        self.device_address = f"{ip}:{port}"
        
        # Ensure ADB executable exists
        if not Path(self.adb_path).exists():
            # Fallback to standard system adb
            self.adb_path = "adb"
            print("Warning: HD-Adb.exe not found. Falling back to system 'adb'.")
            
        self.connect()

    def run_cmd(self, args):
        """Run an ADB command and return stdout/stderr."""
        cmd = [self.adb_path] + args
        try:
            result = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, timeout=5)
            return result.returncode, result.stdout.strip(), result.stderr.strip()
        except subprocess.TimeoutExpired:
            return -1, "", "Command timed out"
        except Exception as e:
            return -1, "", str(e)

    def connect(self):
        """Connect to the BlueStacks instance."""
        print(f"Connecting to ADB device at {self.device_address}...")
        
        # Force kill server and start clean to prevent daemon conflicts
        self.run_cmd(["kill-server"])
        self.run_cmd(["start-server"])
        
        # Connect
        code, stdout, stderr = self.run_cmd(["connect", self.device_address])
        print(f"ADB Connect result: {stdout} {stderr}")
        
        # Verify connection
        code, stdout, stderr = self.run_cmd(["devices"])
        print(f"ADB Devices list:\n{stdout}")
        
        return self.is_connected()

    def is_connected(self):
        """Check if the target device is connected and authorized."""
        code, stdout, stderr = self.run_cmd(["devices"])
        for line in stdout.splitlines():
            if self.device_address in line and "device" in line and "offline" not in line:
                return True
        return False

    def tap(self, x, y, relative=True, img_size=(1080, 2400)):
        """
        Send a tap event to the device.
        
        Args:
            x, y (float or int): Coordinates of the tap.
            relative (bool): If True, coordinates are 0-1 range floats.
            img_size (tuple): Width, Height tuple for scaling.
        """
        if relative:
            w, h = img_size
            target_x = int(x * w)
            target_y = int(y * h)
        else:
            target_x = int(x)
            target_y = int(y)
            
        # Send tap command via adb shell
        # We specify the device to make sure it goes to the correct instance
        args = ["-s", self.device_address, "shell", "input", "tap", str(target_x), str(target_y)]
        code, stdout, stderr = self.run_cmd(args)
        return code == 0

    def swipe(self, x1, y1, x2, y2, duration_ms=250, relative=True, img_size=(1080, 2400)):
        """Send a swipe gesture to the device."""
        if relative:
            w, h = img_size
            x1, y1 = int(x1 * w), int(y1 * h)
            x2, y2 = int(x2 * w), int(y2 * h)
        
        args = ["-s", self.device_address, "shell", "input", "swipe", 
                str(x1), str(y1), str(x2), str(y2), str(duration_ms)]
        code, stdout, stderr = self.run_cmd(args)
        return code == 0

if __name__ == "__main__":
    # Test connection and tap
    # Port 5685 is verified to be the active instance port
    controller = ADBController(port=5685)
    if controller.is_connected():
        print("Successfully connected to active BlueStacks instance!")
        # Perform test tap (e.g. at center of the screen)
        success = controller.tap(0.5, 0.5)
        print(f"Test tap result: {success}")
    else:
        print("Failed to connect to BlueStacks.")
