from playsound import playsound
import sys
import os

print("Testing audio setup...")

# Check if we can access the sound system
try:
    # Try to play a system sound (Windows)
    import winsound
    print("✅ Windows sound system accessible")
    print("🔊 Playing test beep...")
    winsound.Beep(1000, 500)  # 1000 Hz for 500ms
    print("✅ Audio test completed!")
except Exception as e:
    print(f"❌ Audio system error: {e}")

print("\n📁 Current directory contents:")
for file in os.listdir('.'):
    if file.endswith(('.mp3', '.wav', '.ogg')):
        print(f"🎵 Found audio file: {file}")
        
if not any(file.endswith(('.mp3', '.wav', '.ogg')) for file in os.listdir('.')):
    print("❌ No audio files found in current directory")
    print("\n💡 To fix this:")
    print("1. Download Halloween sound effects as MP3 files")
    print("2. Name them: vampire.mp3, zombie.mp3, witch.mp3, ghost.mp3")
    print("3. Place them in the same folder as hallowmain.py")