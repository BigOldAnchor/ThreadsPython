import multiprocessing
import time
import random

def processamento(id):
    pulo: int = 0
    totalPercorrido: int = 0 

    while totalPercorrido < 100:
        pulo = random.randint(1, 5)
        totalPercorrido += pulo

        if totalPercorrido < 100:
            print(f"Sapo {id} pulou {pulo} centímetros e percorreu {totalPercorrido} no total.")
            time.sleep(0.5)
        else:
            print(f"Sapo {id} chegou na linha de chegada.")

def main():
    i: int = 0
    params: int = [0] * 5

    for i in range(5):
        params[i] = i + 1
    with multiprocessing.Pool(processes=5) as pool:
        pool.map(processamento, params)

if __name__ == "__main__":
    main()