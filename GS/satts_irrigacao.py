import os
import time
import random

def satts_pt():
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
        print("1. Descrição do Projeto")
        print("2. Monitorar Umidade do Solo")
        print("3. Analisar Condições Climáticas")
        print("4. Painel em Tempo Real")
        print("5. Visualizar Histórico de Leituras")
        print("6. Sair\n")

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
            return "RUIM", "Não irrigue! O solo já está úmido ou há alta probabilidade de chuva."
        elif 35 <= water_average <= 65:
            return "POUCO", "Irrigue pouco. Condições moderadas de umidade e clima."
        else:
            return "BOM", "Excelente momento para irrigar! Solo seco e sem previsão de chuva."

    def show_project_description():
        print("==================== DESCRIÇÃO DO PROJETO ====================")
        print(r"""
    O SATTS Irrigation é uma plataforma agrícola inteligente com um painel intuitivo e acessível.
    Projetado especialmente para agricultores com baixa familiaridade tecnológica, ele simplifica o gerenciamento diário do campo.
    O sistema utiliza dados de satélites de órbita baixa para monitorar com precisão a umidade do solo em tempo real.
    Ele analisa constantemente as condições climáticas locais para entregar insights precisos e práticos.
    Indicadores visuais de semáforo guiam perfeitamente os produtores sobre o momento ideal para a irrigação.
    """)
        print("=============================================================")

    def check_moisture_status(percentage):
        if percentage < 30:
            return "VERMELHO - Crítico: O solo está muito seco! Irrigue imediatamente."
        elif 30 <= percentage <= 60:
            return "AMARELO - Alerta: Os níveis de umidade estão caindo. Considere irrigar em breve."
        else:
            return "VERDE - Ideal: A umidade do solo está excelente! Não há necessidade de irrigação."

    def main():
        history_log = [] 
        while True:
            os.system('cls')
            show_programs_name()
            show_options()
            choice = input("Escolha uma opção (1-6): ")

            match choice:
                case "1":
                    print("Você escolheu a opção 1. Abrindo 'Descrição do Projeto'...")
                    time.sleep(1.3)
                    os.system('cls')
                    show_project_description()
                    input("\nPressione Enter para retornar ao menu...")

                case "2":
                    print("Você escolheu a opção 2. Abrindo 'Monitorar Umidade do Solo'...")    
                    time.sleep(1.3)       
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    status_message = check_moisture_status(moisture)
                    history_log.append(f"Verificação de Umidade: {moisture:.2f}% -> {status_message}")
                    print("====================== RELATÓRIO DE UMIDADE DO SOLO ======================")
                    print(f"📡 Status da Telemetria via Satélite: Conectado")
                    print(f"💧 Umidade Atual do Solo            : {moisture:.2f}%")
                    print("------------------------------------------------------------------")
                    print(f"🚦 VEREDITO: {status_message}")
                    print("==================================================================")
                    input("\nPressione Enter para retornar ao menu...")     

                case "3":
                    print("Você escolheu a opção 3. Abrindo 'Analisar Condições Climáticas'...")
                    time.sleep(1.3)
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    recommendation_status, recommendation_text = calculate_irrigation_recommendation(moisture, op_prob)
                    history_log.append(f"Análise Climática: Prob. de Chuva {op_prob}% | Recomendação: {recommendation_status}")
                    print("=================== ANÁLISE DAS CONDIÇÕES CLIMÁTICAS ===================")
                    print(f"📡 Varredura de Telemetria  : Ativa")
                    print(f"🌡️  Temperatura do Ar        : {g_temp}°C")
                    print(f"🌱 Temperatura do Solo      : {s_temp}°C")
                    print(f"🌧️  Probabilidade de Chuva  : {op_prob}%")
                    print("-------------------------------------------------------------------")
                    print(f"📊 RECOMENDAÇÃO DE REGA     : [{recommendation_status}]")
                    print(f"💡 ORIENTAÇÃO               : {recommendation_text}")
                    print("===================================================================")
                    input("\nPressione Enter para retornar ao menu...")

                case "4":
                    print("Você escolheu a opção 4. Abrindo 'Painel em Tempo Real'...")
                    time.sleep(1.3)
                    os.system('cls')
                    g_temp, s_temp, moisture, op_prob = fetch_satellite_data()
                    irrigation = calculate_irrigation_recommendation(moisture, op_prob)
                    print(
        f"=====================================================================\n"
        f"                      PAINEL EM TEMPO REAL SATTS\n"
        f"=====================================================================\n"
        f" STATUS DA IRRIGAÇÃO: [{irrigation[0]}]\n"
        f"=====================================================================\n"
        f"[💧 UMIDADE DO SOLO] ------------------------------------------------\n"
        f"Status Atual: {moisture:.2f}%\n\n"
        f" [🌤️ CLIMA E TEMPERATURA] ----------------------------------------\n"
        f" Temp. do Ar: {g_temp}°C | Temp. do Solo: {s_temp}°C\n"
        f" Probabilidade de Chuva: {op_prob}%\n\n"
        f"[🌱 RECOMENDAÇÃO DE CULTIVO] ------------------------------------------\n"
        f"Cultivo Recomendado: Milho\n"
        f"Motivo: Umidade ideal do solo e temperatura sazonal estável.\n"
        f"=====================================================================")
                    input("\nPressione Enter para retornar ao menu...")

                case "5":
                    print("Você escolheu a opção 5. Abrindo 'Visualizar Histórico de Leituras'...")
                    time.sleep(1.3)
                    os.system('cls')
                    print("====================== HISTÓRICO DE LEITURAS ======================")
                    if not history_log:
                        print(" Nenhum registro gravado ainda. Por favor, execute a Opção 2 ou a Opção 3 primeiro!")
                    else:
                        for index, log in enumerate(history_log, 1):
                            print(f" [{index}] {log}")
                    print("==================================================================")
                    input("\nPressione Enter para retornar ao menu...")

                case "6":
                    print("Saindo do sistema. Até mais!")
                    time.sleep(1.3)
                    os.system('cls')
                    break
                
                case _:
                    print("Opção inválida! Por favor, tente novamente.\n")
                    input("Pressione Enter para continuar...")

    main()

if __name__ == "__main__":
    satts_pt()