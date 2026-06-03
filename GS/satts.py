from satts_irrigacao import satts_pt
from satts_irrigation import satts_en
import os
import time

def menu_idioma():
    os.system('cls')
    print(r"""
    _________   ____________________________________
   /   _____/  /  _  \__    ___/\__    ___/   _____/
   \_____  \  /  /_\  \|    |     |    |  \_____  \ 
   /        \/    |    \    |     |    |  /        \
  /_______  /\____|__  /____|     |____| /_______  /
          \/         \/                          \/ 
    """)

    print("Qual seu idioma de preferência? / What is your preferred language?")
    print("1 - English (EN)")
    print("2 - Português (BR)\n")

    idioma = input("Escolha entre / Choose (1-2): ")

    if idioma == "1":
        print("\nLoading system in English...")
        time.sleep(1)
        satts_en()

    elif idioma == "2":
        print("\nCarregando o sistema em Português...")
        time.sleep(1)
        satts_pt()

    else:
        print("Opção inválida! Reinicie o programa. / Invalid option! Restart the program.")
        time.sleep(2)
        menu_idioma()

if __name__ == "__main__":
    menu_idioma()