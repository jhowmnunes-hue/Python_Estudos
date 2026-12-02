#modulo time = me da funções de tempo
import time
print(time.time())
print(time.localtime())
x = time.time()
print(f'Local time: {time.ctime(x)}')
