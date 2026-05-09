import multiprocessing
import time
import platform
import subprocess

def processamento(id):
    media: str = ''
    
    if platform.system() == "Windows":
        comandoUol = ["ping", "-4", "-n", "10", "www.uol.com"]
        comandoTerra = ["ping", "-4", "-n", "10", "www.terra.com"]
        comandoGoogle = ["ping", "-4", "-n", "10", "www.google.com"]
    else:
        comandoUol = ["ping", "-4", "-c", "10", "www.uol.com"]
        comandoTerra = ["ping", "-4", "-c", "10", "www.terra.com"]
        comandoGoogle = ["ping", "-4", "-c", "10", "www.google.com"]
    
    comandos = [comandoUol, comandoTerra, comandoGoogle]
    nomes = ["UOL", "Terra", "Google"]
    
    for i in range(len(comandos)):
        resultado = subprocess.run(comandos[i], capture_output=True, text=True)
        saida = resultado.stdout
        linhas = saida.split("\n")
        time.sleep(id)

        if platform.system() == "Windows":
            for linha in linhas:
                if "M" in linha or "m" in linha:  
                    if "M" in linha:
                        partes = linha.split("=")
                        media = partes[-1].strip()
                        
                        print(f"Thread # {id} {nomes[i]} - Média do ping: {media}")
                        break
            else:  
                for linha in linhas:
                    if "avg" in linha:
                        partes = linha.split("=")[1].strip()
                        valores = partes.split("/")
                        media = valores[1] 
                        
                        print(f"Thread # {id} {nomes[i]} - Média do ping: {media}")
                        break
                    

def main():
    i: int = 0
    params = [0] * 3

    for i in range(3):
        params[i] = i + 1
    with multiprocessing.Pool(processes=3) as pool:
        pool.map(processamento, params)

if __name__ == "__main__":
    main()

        