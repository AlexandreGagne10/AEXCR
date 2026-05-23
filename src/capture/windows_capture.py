# -*- coding: utf-8 -*-
import win32gui
import win32con
import mss
import numpy as np
import cv2
import time
from src.config.settings import TARGET_RESOLUTION

class WindowsCapture:
    def __init__(self, window_title="BlueStacks"):
        self.window_title = window_title
        self.hwnd = None
        self.sct = mss.mss()
        self.find_window()
        
    def find_window(self):
        """Find the window handle matching the title."""
        def callback(hwnd, extra):
            title = win32gui.GetWindowText(hwnd)
            if self.window_title.lower() in title.lower():
                # Make sure it's visible and not a background helper window
                if win32gui.IsWindowVisible(hwnd):
                    self.hwnd = hwnd
                    return False  # Stop enumerating
            return True
            
        win32gui.EnumWindows(callback, None)
        if not self.hwnd:
            print(f"Warning: Window '{self.window_title}' not found. Will fall back to capturing full screen.")
        else:
            print(f"Found window '{win32gui.GetWindowText(self.hwnd)}' with HWND {self.hwnd}")

    def get_client_rect(self):
        """Get the screen coordinates of the client area of the window."""
        if not self.hwnd or not win32gui.IsWindow(self.hwnd):
            self.hwnd = None
            self.find_window()
            if not self.hwnd:
                return None
                
        try:
            # Get window state
            if win32gui.IsIconic(self.hwnd):
                # Window is minimized, restore it
                win32gui.ShowWindow(self.hwnd, win32con.SW_RESTORE)
                time.sleep(0.5)

            # Get client coordinates (excluding borders, title bar)
            left, top, right, bottom = win32gui.GetClientRect(self.hwnd)
            width = right - left
            height = bottom - top

            # Translate client top-left to screen coordinates
            screen_left, screen_top = win32gui.ClientToScreen(self.hwnd, (left, top))
            return {
                "top": screen_top,
                "left": screen_left,
                "width": width,
                "height": height
            }
        except Exception as e:
            print(f"Error getting window client rect: {e}")
            self.hwnd = None
            return None

    def read(self):
        """
        Captures the window region, resizes to TARGET_RESOLUTION, and returns BGR image.
        Matches the cv2.VideoCapture interface.
        
        Returns:
            ret (bool): True if capture succeeded, False otherwise
            frame (np.ndarray): BGR image with shape (TARGET_RESOLUTION[1], TARGET_RESOLUTION[0], 3)
        """
        rect = self.get_client_rect()
        if not rect:
            # Fallback to full screen if window not found
            monitor = self.sct.monitors[1]  # primary monitor
            screenshot = self.sct.grab(monitor)
            frame = np.array(screenshot)[:, :, :3]  # BGRA -> BGR
            frame = cv2.resize(frame, TARGET_RESOLUTION)
            return True, frame

        try:
            # Grab the screen region
            screenshot = self.sct.grab(rect)
            # Convert BGRA to BGR numpy array
            frame = np.array(screenshot)[:, :, :3]
            
            # Resize to the target resolution (1080x2400)
            if frame.shape[0] != TARGET_RESOLUTION[1] or frame.shape[1] != TARGET_RESOLUTION[0]:
                frame = cv2.resize(frame, TARGET_RESOLUTION)
                
            return True, frame
        except Exception as e:
            print(f"Error capturing frame: {e}")
            return False, None

    def close(self):
        if self.sct:
            self.sct.close()

if __name__ == "__main__":
    # Test capture loop
    cap = WindowsCapture("BlueStacks")
    start_time = time.time()
    count = 0
    while count < 30:
        ret, frame = cap.read()
        if ret:
            count += 1
            # Verify shape
            print(f"Captured frame {count} shape: {frame.shape} (VRAM contiguous: {frame.flags['C_CONTIGUOUS']})")
        time.sleep(0.03)
    print(f"Captured 30 frames in {time.time() - start_time:.2f} seconds.")
    cap.close()
