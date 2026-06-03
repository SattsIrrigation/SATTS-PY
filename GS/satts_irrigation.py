import os
import time
import random

def satts_en():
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

    def fetch_satellite_data():
        general_temp = random.randint(0, 40)
        certainty = random.randint(0, 100)
        area = random.randint(0, 100)
        op_probability = (certainty * area) // 100

        if general_temp >= 35:
            soil_temp = random.randint(30, 40)
            moisture = random.uniform(10.0, 35.0)
        elif general_temp >= 30:
            soil_temp = random.randint(25, 35)
            moisture = random.uniform(25.0, 55.0)
        elif general_temp >= 25:
            soil_temp = random.randint(20, 30)
            moisture = random.uniform(40.0, 70.0)
        elif general_temp >= 20:
            soil_temp = random.randint(15, 25)
            moisture = random.uniform(50.0, 85.0)
        elif general_temp >= 15:
            soil_temp = random.randint(10, 20)
            moisture = random.uniform(60.0, 90.0)
        elif general_temp >= 10:
            soil_temp = random.randint(5, 15)
            moisture = random.uniform(65.0, 95.0)
        elif general_temp >= 5:
            soil_temp = random.randint(0, 10)
            moisture = random.uniform(70.0, 98.0)
        else:
            soil_temp = random.randint(0, 5)
            moisture = random.uniform(75.0, 100.0)

        return general_temp, soil_temp, moisture, op_probability

    def calculate_irrigation_recommendation(moisture, rain_chance):
        water_average = (moisture + rain_chance) / 2
        if water_average > 65:
            return "BAD", "Do not irrigate! The soil is already wet or there is a high chance of rain."
        elif 35 <= water_average <= 65:
            return "LITTLE", "Irrigate a little. Moderate moisture and weather conditions."
        else:
            return "GOOD", "Excellent time to irrigate! Dry soil and no rain forecast."

    def show_project_description():
        print("==================== PROJECT DESCRIPTION ====================")
        print(r"""
    SATTS Irrigation is a smart agricultural platform with an intuitive, accessible dashboard.
    Specially designed for farmers with low tech familiarity, it simplifies daily field management.
    The system leverages low-orbit satellite data to precisely monitor real-time soil moisture.
    It constantly analyzes local weather conditions to deliver accurate, actionable insights.
    Visual traffic-light indicators seamlessly guide producers on the optimal timing for irrigation.
    """)
        print("=============================================================")

    def check_moisture_status(percentage):
        if percentage < 30:
            return "RED - Critical: Soil is too dry! Irrigate immediately."
        elif 30 <= percentage <= 60:
            return "YELLOW - Warning: Moisture levels are dropping. Consider irrigation soon."
        else:
            return "GREEN - Optimal: Soil moisture is ideal! No irrigation needed."

    def main():
        history_log = [] 
        while True:
            os.system('cls')
            show_programs_name()
            show_options()
            choice = input("Choose an option (1-6): ")

            match choice:
                case "1":
                    print("You chose option 1. Opening 'Project Description'...")
                    time.sleep(1.3)
                    os.system('cls')
                    show_project_description()
                    input("\nPress Enter to return to the menu...")

                case "2":
                    print("You chose option 2. Opening 'Monitor Soil Moisture'...")    
                    time.sleep(1.3)       
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    status_message = check_moisture_status(moisture)
                    history_log.append(f"Moisture Check: {moisture:.2f}% -> {status_message}")
                    print("====================== SOIL MOISTURE REPORT ======================")
                    print(f"📡 Satellite Telemetry Status: Connected")
                    print(f"💧 Current Soil Moisture     : {moisture:.2f}%")
                    print("------------------------------------------------------------------")
                    print(f"🚦 VEREDICT: {status_message}")
                    print("==================================================================")
                    input("\nPress Enter to return to the menu...")     

                case "3":
                    print("You chose option 3. Opening 'Analyze Weather Conditions'...")
                    time.sleep(1.3)
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    recommendation_status, recommendation_text = calculate_irrigation_recommendation(moisture, op_prob)
                    history_log.append(f"Weather Analysis: Rain Prob {op_prob}% | Recommendation: {recommendation_status}")
                    print("=================== WEATHER CONDITIONS ANALYSIS ===================")
                    print(f"📡 Telemetry Scan    : Active")
                    print(f"🌡️  Air Temperature   : {g_temp}°C")
                    print(f"🌱 Soil Temperature  : {s_temp}°C")
                    print(f"🌧️  Rain Probability  : {op_prob}%")
                    print("-------------------------------------------------------------------")
                    print(f"📊 IRRIGATION TARGET: [{recommendation_status}]")
                    print(f"💡 ADVICE            : {recommendation_text}")
                    print("===================================================================")
                    input("\nPress Enter to return to the menu...")

                case "4":
                    print("You chose option 4. Opening 'Real-Time Dashboard'...")
                    time.sleep(1.3)
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    irrigation = calculate_irrigation_recommendation(moisture, op_prob)
                    print(
        f"=====================================================================\n"
        f"                      SATTS REAL-TIME DASHBOARD\n"
        f"=====================================================================\n"
        f" STATUS IRRIGATION: [{irrigation[0]}]\n"
        f"=====================================================================\n"
        f"[💧 SOIL MOISTURE] ------------------------------------------------\n"
        f"Current Status: {moisture:.2f}%\n\n"
        f" [🌤️ WEATHER & TEMPERATURE] ----------------------------------------\n"
        f" Air Temp: {g_temp}°C | Soil Temp: {s_temp}°C\n"
        f" Rain Probability: {op_prob}%\n\n"
        f"[🌱 CROP RECOMMENDATION] ------------------------------------------\n"
        f"Recommended Crop: Corn\n"
        f"Reason: Ideal soil moisture and stable seasonal temperature.\n"
        f"=====================================================================")
                    input("\nPress Enter to return to the menu...")

                case "5":
                    print("You chose option 5. Opening 'View Readings History'...")
                    time.sleep(1.3)
                    os.system('cls' if os.name == 'nt' else 'clear')
                    print("====================== READINGS HISTORY LOG ======================")
                    if not history_log:
                        print(" No logs recorded yet. Please run Option 2 or Option 3 first!")
                    else:
                        for index, log in enumerate(history_log, 1):
                            print(f" [{index}] {log}")
                    print("==================================================================")
                    input("\nPress Enter to return to the menu...")

                case "6":
                    print("Exiting the system. Goodbye!")
                    time.sleep(1.3)
                    os.system('cls')
                    break
                
                case _:
                    print("Invalid option! Please try again.\n")
                    input("Press Enter to continue...")

    main() 

if __name__ == "__main__":
    satts_en()