import random
import time

def rolar_dado(lados, modificador=0):
    resultado_dado = random.randint(1, lados)
    total = resultado_dado + modificador
    return resultado_dado, total

def iniciar_sistema():
    print("="*40)
    print("SISTEMA DE ROLAGEM DINÂMICO")
    print("="*40)
    
    while True:
        print("\n" + "-"*40)
        # Agora o usuário digita qualquer dado que quiser
        escolha = input("Quantos lados tem o dado? (Ex: 20 para D20) ou digite 'sair': ")
        
        # O .lower() transforma o que o usuário digitou em minúsculo para garantir que 'SAIR' ou 'Sair' funcionem
        if escolha.lower() == 'sair':
            print("\nEncerrando o sistema...")
            break 
            
        # Aqui entra a verificação inteligente
        try:
            lados = int(escolha) # Tenta converter a escolha do dado para número
            
            # Trava extra: não existe dado com 0 ou menos lados
            if lados <= 1:
                print("\n[ERRO] O dado precisa ter pelo menos 2 lados")
                continue

            modificador = int(input("Qual o modificador? (Digite 0 se não houver): ")) # Tenta converter o modificador
            
        except ValueError:
            # Se o usuário digitar letras em qualquer uma das perguntas acima, o código cai direto aqui
            print("\n[ERRO] Entrada inválida! Por favor, digite apenas números.")
            continue
            
        print(f"\nRolando um D{lados}...")
        time.sleep(1) 
        
        dado, total = rolar_dado(lados, modificador)
        print(f"-> Resultado no D{lados}: {dado}")
        print(f"-> Total (com modificador): {total}")

if __name__ == "__main__":
    iniciar_sistema()