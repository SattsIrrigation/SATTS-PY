import os
import time

def show_programs_name():
    print(r"""
 _________   ____________________________________
 /   _____/  /  _  \__    ___/\__    ___/   _____/
 \_____  \  /  /_\  \|    |     |    |  \_____  \ 
 /        \/    |    \    |     |    |  /        \
/_______  /\____|__  /____|     |____| /_______  /
        \/         \/                          \/ 
""")

def show_options():
    print("1. Project Description")
    print("2. Monitor Soil Moisture")
    print("3. Analyze Weather Conditions")
    print("4. Real-Time Dashboard")
    print("5. View Readings History")
    print("6. Quit\n")

def main():
    history_log = [] 
    
    while True:
        show_programs_name()
        show_options()
        choice = input("Choose an option (1-6): ")

        match choice:
            case "1":
                print("You choose option 1. Opening 'Project Description'")
                time.sleep(1.3)
                show_project_description()
                pass
            case "2":
                print("You choose option 2. Opening 'Monitor Soil Moisture'")    
                time.sleep(1.3)            
                pass
            case "3":
                print("You choose option 3. Opening 'Analyze Weather Conditions'")
                time.sleep(1.3)
                pass
            case "4":
                print("You choose option 4. Opening 'Real-Time Dashboard'")
                time.sleep(1.3)
                pass
            case "5":
                print("You choose option 5. Opening 'View Readings History'")
                time.sleep(1.3)
                pass
            case "6":
                print("Exiting the system. Goodbye!")
                time.sleep(1.3)
                break
            case _:
                print("Invalid option! Please try again.\n")
                input("Press Enter to continue...")
                time.sleep(1.5)

def show_project_description():
    print("===== PROJECT DESCRIPTION =====")
    print(r"""
SATTS Irrigation is a smart agricultural platform with an intuitive, accessible dashboard.
Specially designed for farmers with low tech familiarity, it simplifies daily field management.
The system leverages low-orbit satellite data to precisely monitor real-time soil moisture.
It constantly analyzes local weather conditions to deliver accurate, actionable insights.
Visual traffic-light indicators seamlessly guide producers on the optimal timing for irrigation.
""")

def check_moisture_status(percentage):
    if percentage < 30:
        return "RED - Critical: Soil is too dry! Irrigate immediately."
    elif 30 <= percentage <= 60:
        return "YELLOW - Warning: Moisture levels are dropping. Consider irrigation soon."
    else:
        return "GREEN - Optimal: Soil moisture is ideal! No irrigation needed."












