import speech_recognition as sr
        # ... बाकी इम्पोर्ट ...
import subprocess

from main import speak, take_command, wish_me # यह सबसे ऊपर होना बहुत ज़रूरी है

        # ... (आपका बाकी कोड: speak, record_audio, take_command, wish_me) ...

        # --- मुख्य फंक्शन ---
def run_jarvis():
            wish_me()

            while True:
                # ... (वेक वर्ड सुनने का कोड) ...

                print("--- Waiting for command ---")
                command = take_command()

                if not command:
                    continue

                # >>>>>>>>>> सबसे महत्वपूर्ण बदलाव यहाँ है <<<<<<<<<<
                if 'open camera' in command or 'camera kholo' in command:
                    speak("Sure, opening Photo Booth...")
                    print("\nDEBUG: AppleScript के जरिए Photo Booth खोलने की कोशिश...")
                    
                    # यह जादुई स्क्रिप्ट है जो परमिशन पॉप-अप लाएगी
                    script = """
                    tell application "Photo Booth"
                        activate
                    end tell
                    """
                    
                    try:
                        # हम osascript (AppleScript Runner) को कॉल कर रहे हैं
                        subprocess.run(["osascript", "-e", script], check=True)
                        print("DEBUG: स्क्रिप्ट सफलतापूर्वक चल गई।")
                    except Exception as e:
                        print(f"DEBUG ERROR: {e}")
                        speak("मुझे कैमरा खोलने की परमिशन नहीं मिल रही है।")
                # >>>>>>>>>>>>>>>>>>> बदलाव खत्म <<<<<<<<<<<<<<<<<<<<

                # ... (बाकी कमांड्स: time, date, आदि) ...