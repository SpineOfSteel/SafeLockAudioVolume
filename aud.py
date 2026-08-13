import datetime
import time
import comtypes
from pycaw.pycaw import AudioUtilities
from pycaw.callbacks import MMNotificationClient

def set_windows_volume_safely():    
    percentage = 15 # SET DEFAULT VOLUME HERE

    """Instantly logs details, mutes system, sets volume slider, and unmutes safely."""
    
    try:
        comtypes.CoInitialize()
        
        device = AudioUtilities.GetSpeakers()
        volume = device.EndpointVolume
        
        # Capture current time and volume status before modification
        current_time = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        prev_volume_scalar = volume.GetMasterVolumeLevelScalar()
        prev_volume_percentage = round(prev_volume_scalar * 100)
        
        print(f"[{current_time}] Previous system volume: {prev_volume_percentage}%")
        
        # Step 1: Instantly mute to kill any immediate popping noise
        volume.SetMute(True, None)
        
        # Step 2: Set volume directly using pycaw's high-level percentage property (0.0 to 1.0)
        volume.SetMasterVolumeLevelScalar(percentage / 100.0, None)
        
        # Step 3: Safely bring audio back online at the precise target level
        volume.SetMute(False, None)
        print(f"[{current_time}] [⚡ SAFE-LOCK] Volume forced to {percentage}%")
        
    except Exception as e:
        print(f"[ERROR] Could not safely adjust volume: {e}")
    finally:
        comtypes.CoUninitialize()

class AudioDeviceNotificationClient(MMNotificationClient):
    """Listens directly to Windows kernel-level audio hardware events."""
    
    def OnDeviceStateChanged(self, device_id, new_state):
        if new_state == 1: # DEVICE_STATE_ACTIVE
            print("\n[ALERT] Hardware connection state changed to ACTIVE!")
            set_windows_volume_safely()

    def OnDeviceAdded(self, device_id):
        print("\n[ALERT] New audio device registered by Windows!")
        set_windows_volume_safely()

    def OnDefaultDeviceChanged(self, flow, role, default_device_id):
        if flow == 0:  # eRender (Playback/Speakers)
            print("\n[ALERT] Windows Default Playback Device Switched!")
            set_windows_volume_safely()

# Initialize COM for the main application thread
comtypes.CoInitialize()

# Register the native event listener with Windows
enumerator = AudioUtilities.GetDeviceEnumerator()
client = AudioDeviceNotificationClient()
enumerator.RegisterEndpointNotificationCallback(client)

print("--- Windows Real-Time Safe Audio Monitor Active ---")
print("Listening for hardware changes instantly... Press Ctrl+C to exit.")

try:
    while True:
        time.sleep(0.1)
except KeyboardInterrupt:
    print("\nMonitoring stopped.")
finally:
    enumerator.UnregisterEndpointNotificationCallback(client)
    comtypes.CoUninitialize()
