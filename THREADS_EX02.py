import multiprocessing 
import random
import time

def processamento(id_linha, valores):
    soma = 0

    for valor in valores:
        soma += valor
        time.sleep(0.2)  # pausa de 0.2 segundos

    print(f"Linha {id_linha} -> Valores: {valores} -> Soma = {soma}")

def main():
    params = []
    for id in range(3):
        v1 = random.randint(1, 100)
        v2 = random.randint(1, 100)
        v3 = random.randint(1, 100)
        v4 = random.randint(1, 100)
        v5 = random.randint(1, 100)
        valores = [v1, v2, v3, v4, v5]
        params.append((id + 1, valores))

    with multiprocessing.Pool(processes=5) as pool:
        pool.starmap(processamento, params) 

    print("Todos os processos finalizaram.")

if __name__ == "__main__":
    main()