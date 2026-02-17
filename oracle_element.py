import os
import time
import datetime
import random
import concurrent.futures
import pathlib
from dataclasses import dataclass
from typing import Tuple, List, Dict, Any

# ==========================================
# 0. CORE UTILITIES & IDENTITY
# ==========================================

SYSTEM_IDENTITY = """
SYSTEM: Regret Tracker Core (v1.0)
OPERATOR: Authorized User
MISSION: To analyze biometric and financial data for 'Regret Leaks'.
PROTOCOL: Privacy-First. Local Inference Only.
"""

def speak(text, rate=-1):
    """The Voice of EREBUS (Mocked for non-OS environment)."""
    print(f"    [EREBUS]: {text}")

def get_input(prompt_text):
    """Gets user command input."""
    return input(f"\n{prompt_text}").strip().lower()

def save_memory(mood, user_input):
    """Mocks logging interaction to the Journal."""
    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"[{timestamp}] [{mood.upper()}] {user_input}\n"
    # NOTE: In a real environment, this would write to architect_journal.txt
    pass 
    
# ==========================================
# 1. FILE ORACLE (from file_oracle.py & main_audit_system.py)
#    Regret-Reduction Factor ($\text{R}_R$) Logic
# ==========================================

@dataclass
class RRReport:
    """Structured output for the Regret Reduction Audit."""
    file_name: str
    file_type: str
    data_size: int
    initial_risk_score: int
    rr_factor: float
    rr_level: str
    
def get_rr_level(rr_factor: float) -> Tuple[float, str]:
    """Determines the verbal level and factor value for the R_R audit."""
    if rr_factor > 100:
        return rr_factor, "High Value - Immediate Action"
    elif rr_factor > 50:
        return rr_factor, "Medium Value - Monitor Closely"
    else:
        return rr_factor, "Low Value - Stable Asset"

def scan_financial_document(file_path: str) -> RRReport:
    """
    Simulates File Oracle analysis, calculating the R_R Factor.
    The formula: $R_R = \frac{\text{Risk Score} \times \text{Data Size}}{100}$.
    """
    
    # 1. Simulate reading the file and extracting data points
    file_name = os.path.basename(file_path)
    file_type = os.path.splitext(file_path)[1].upper()
    data_size = len(file_name) + random.randint(50, 200) # Mock data size
    
    # 2. Assign a random 'risk' for simulation (0 to 100)
    initial_risk_score = random.randint(10, 95)  
    
    # 3. Apply the core R_R analysis logic
    rr_factor = (initial_risk_score * data_size) / 100 
    _, rr_level = get_rr_level(rr_factor)
    
    # Simulate processing time for concurrency demonstration
    time.sleep(random.uniform(0.1, 0.5)) 
    
    # 4. Compile the final structured report
    return RRReport(
        file_name=file_name,
        file_type=file_type,
        data_size=data_size,
        initial_risk_score=initial_risk_score,
        rr_factor=rr_factor,
        rr_level=rr_level
    )

def launch_concurrent_scan(files_to_scan: List[str]):
    """Initiates the multi-threaded financial/regret analysis scan."""
    speak("Initiating concurrent financial audit (File Oracle online)...")
    
    if not files_to_scan:
        speak("No assets found for scanning.")
        return
    
    speak(f"Found {len(files_to_scan)} assets. Processing concurrently with max 4 threads.")
    
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as executor:
        future_to_file = {
            executor.submit(scan_financial_document, file_path): file_path 
            for file_path in files_to_scan
        }
        
        for future in concurrent.futures.as_completed(future_to_file):
            file_path = future_to_file[future]
            try:
                result = future.result()
                print(f"    [AUDIT COMPLETE] Asset: {result.file_name:<20}")
                print(f"    [REPORT] Risk: {result.initial_risk_score:<3}% | $\text{{R}}_R$ Factor: {result.rr_factor:.2f} ({result.rr_level})")
            except Exception as exc:
                print(f"    [AUDIT FAILED] Asset: {os.path.basename(file_path)} | ERROR: {exc}")
    
    speak("Concurrent audit complete. Regret Factors analyzed.")

# ==========================================
# 2. GHOST LINK (from ghost_link.py)
#    Sensory & Emotional Engine
# ==========================================

class MockDevices:
    """Consolidated class for all device actions."""
    def take_photo(self): return "📸 Phone: Photo Taken"
    def record_audio(self): return "🎙️ Phone: Recording Audio"
    def move_arm(self, movement): return f"🦾 Arm: {movement}"
    def trigger_iot(self, device, action): return f"💡 IoT ({device}): {action}"

class EmotionalEngine:
    """Translates raw biometric data into actionable emotional states."""
    
    def __init__(self):
        self.EMOTION_MAPPING = {
            6: "euphoric", 
            3: "engaged",
            1: "calm",
            -1: "stressed",
            -10: "bored" 
        }
        
    def interpret_input(self, voice_pitch, heart_rate, sonar_dist):
        """Calculates emotional score based on sensor data."""
        score = 0
        
        # 1. Pitch Assessment
        if voice_pitch > 90: score += 3 
        elif voice_pitch > 70: score += 2 
        elif voice_pitch < 50: score -= 2 
        
        # 2. Heart Rate Assessment
        if heart_rate > 100: score += 3
        elif heart_rate > 70: score += 1
        
        # 3. Sonar Distance Assessment (Closer = Higher Score)
        if sonar_dist < 1.0: score += 2  
        
        for min_score, emotion in sorted(self.EMOTION_MAPPING.items(), reverse=True):
            if score >= min_score:
                return emotion
        return "bored" 

class GhostLinkInterface:
    """Manages sensor data and orchestrates physical actions based on emotion."""
    def __init__(self):
        self.engine = EmotionalEngine()
        self.devices = MockDevices()

    def take_action(self, emotion):
        """Orchestrates device actions based on the detected emotion."""
        actions = []
        if emotion == "calm": 
            actions.append(self.devices.trigger_iot("light", "dim"))
        elif emotion == "engaged":
            actions.append(self.devices.move_arm("nod affirmatively"))
            actions.append(self.devices.record_audio())
        elif emotion == "stressed": 
            actions.append(self.devices.trigger_iot("music", "relaxing"))
        elif emotion == "euphoric": 
            actions.append(self.devices.take_photo())
            actions.append(self.devices.move_arm("perform a joyful flourish"))
        elif emotion == "bored":
            actions.append(self.devices.trigger_iot("projector", "screen saver"))
            
        return actions

    def get_simulation_inputs(self):
        """Defines the simulation data points."""
        return [
            {"pitch": 95, "hr": 110, "dist": 0.8}, # Euphoric
            {"pitch": 40, "hr": 65, "dist": 0.5}, # Stressed
            {"pitch": 75, "hr": 85, "dist": 4.0}  # Engaged
        ]

    def process_simulation(self):
        """Runs the simulation and prints results."""
        speak("Ghost Link Biometric Simulation Initiated.")
        print("\n    --- BIO-FEEDBACK SIMULATION ---")
        
        for data in self.get_simulation_inputs():
            time.sleep(0.5)
            emotion = self.engine.interpret_input(data["pitch"], data["hr"], data["dist"])
            actions = self.take_action(emotion)
            
            print(f"\n    [SENSORS] Pitch: {data['pitch']} | HR: {data['hr']} | Dist: {data['dist']}")
            print(f"    [ANALYSIS] Emotion: {emotion.upper()}")
            for action in actions:
                 print(f"    [ACTION] {action}")
            speak(f"Detected {emotion}.")

# ==========================================
# 3. MAIN ARCHITECT CONTROL LOOP 
# ==========================================

# Defines the commands available in each 'tab'
TABS = {
    "CORE": {
        "menu": "CORE (Chat/Strategy) | Commands: [R]egret, [S]ense, [A]udit, [EXIT]",
        "commands": {
            "regret": lambda: print("NOTE: Regret Analysis needs a local LLM (Ollama) to run."),
            "r": lambda: print("NOTE: Regret Analysis needs a local LLM (Ollama) to run."),
            "sense": lambda: GhostLinkInterface().process_simulation(),
            "s": lambda: GhostLinkInterface().process_simulation(),
            "audit": lambda: launch_concurrent_scan(MOCK_AUDIT_FILES),
            "a": lambda: launch_concurrent_scan(MOCK_AUDIT_FILES),
        }
    },
    "INFO": {
        "menu": "EREBUS V43 INFO | Commands: [I]dentity, [T]abs, [E]xplanation",
        "commands": {
            "identity": lambda: speak(SYSTEM_IDENTITY.replace('\n', ' ')),
            "i": lambda: speak(SYSTEM_IDENTITY.replace('\n', ' ')),
            "tabs": lambda: speak("The Tabbed Interface organizes core functions: CORE, FINANCE, UTILITY."),
            "t": lambda: speak("The Tabbed Interface organizes core functions: CORE, FINANCE, UTILITY."),
            "explanation": lambda: speak("The Ghost Link processes biometric data to trigger device actions. The File Oracle uses the Regret-Reduction Factor to prioritize asset auditing based on risk and size."),
            "e": lambda: speak("The Ghost Link processes biometric data to trigger device actions. The File Oracle uses the Regret-Reduction Factor to prioritize asset auditing based on risk and size."),
        }
    }
}

# Mock Files for the Concurrent Audit to run
MOCK_AUDIT_FILES = [
    f"D:\\AI\\Scripts\\Q1_Report.pdf",
    f"D:\\AI\\Scripts\\Trade_Log.csv",
    f"D:\\AI\\Scripts\\Internal_Memo.txt",
    f"D:\\AI\\Scripts\\Risk_Analysis.xlsx",
]

def run_architect():
    current_tab = "CORE"
    
    # os.system('title The Architect AI - v43') # For local environment
    
    speak("Erebus v43 Online. Tabbed Interface Initialized.")
    
    while True:
        # os.system('cls') # For local environment
        
        # Display the current menu
        print("\n=============================================")
        print(f"|| EREBUS CORE SYSTEM (Tab: {current_tab}) ||")
        print("=============================================")
        print(TABS[current_tab]['menu'])
        print("---------------------------------------------")
        
        # Display available tabs to switch to
        tab_list = " | ".join([f"[{t}]" for t in TABS.keys() if t != current_tab])
        print(f"|| Change Tab: {tab_list} ||")
        print("=============================================")
        
        user_input = get_input("COMMAND >> ")

        if user_input in ["exit", "quit", "q"]:
            speak("Goodbye, Architect. Remember we are all architects of our reality.")
            break
        
        # --- TAB SWITCHING LOGIC ---
        if user_input.upper() in TABS:
            current_tab = user_input.upper()
            speak(f"Tab switched to {current_tab}.")
            continue
            
        # --- COMMAND EXECUTION LOGIC ---
        current_commands = TABS[current_tab]['commands']
        
        # Check for full command name or single-letter abbreviation
        executed = False
        for cmd_name, func in current_commands.items():
            if user_input == cmd_name or user_input == cmd_name[0]:
                func()
                executed = True
                break
        
        if not executed:
            # If the command is not a known function, send it to the Brain for conversation
            if user_input:
                speak("I didn't recognize that command. Sending to the Cortex.")
                save_memory("USER", user_input)

if __name__ == "__main__":
    run_architect()