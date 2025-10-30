import multiprocessing
import time
import random

N = 5  # Numero de filosofos

def filosofo(i, tenedores):
    izquierdo = i
    derecho = (i + 1) % N

    while True:
        print(f"Filosofo[{i+1}] piensa...")
        time.sleep(random.uniform(1, 2))  # Simula el tiempo de pensamiento

        print(f"Filosofo[{i+1}] hambriento...")

        # Tomar los tenedores
        tenedores[izquierdo].acquire()
        tenedores[derecho].acquire()

        print(f"Filosofo[{i+1}] usa cubiertos ({izquierdo+1}, {derecho+1})")
        time.sleep(random.uniform(1.5, 2.5))  # Simula el tiempo de comer

        # Devolver los tenedores
        tenedores[izquierdo].release()
        tenedores[derecho].release()

        print(f"Filosofo[{i+1}] regresa los cubiertos ({izquierdo+1}, {derecho+1})")

        time.sleep(random.uniform(1, 2))  # Pausa antes de volver a pensar


if __name__ == "__main__":
    # Crear un semaforo por cada tenedor
    tenedores = [multiprocessing.Semaphore(1) for _ in range(N)]

    # Crear y lanzar los procesos
    procesos = []
    for i in range(N):
        p = multiprocessing.Process(target=filosofo, args=(i, tenedores))
        procesos.append(p)
        p.start()

    # Esperar a que todos terminen (En este caso nunca termina)
    for p in procesos:
        p.join()
