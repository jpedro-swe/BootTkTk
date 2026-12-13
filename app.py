import webbrowser
import pyautogui
from time import sleep

# webbrowser.open('http://tiktok.com')
# sleep(5)
# pyautogui.click(37,580, duration=2)
# sleep(5)
# pyautogui.click(394,504, duration=2)
# sleep(5)
# pyautogui.click(442,450, duration=2)
# sleep(5)
# pyautogui.click(357,536, duration=2)
# sleep(5)
# pyautogui.write("SEU@gmail.com")
# sleep(5)
# pyautogui.click(322,600, duration=2)
# sleep(5)
# pyautogui.write("SUA SENHA")
# sleep(5)
# pyautogui.click(336,710, duration=2)
import webbrowser
import pyautogui
import random
from time import sleep

pyautogui.FAILSAFE = True

BOTAO_X, BOTAO_Y = 599, 821   # centro do botão de curtir
RAIO = 20                      # metade do lado da região analisada

def esta_curtido():
    img = pyautogui.screenshot(region=(BOTAO_X - RAIO, BOTAO_Y - RAIO, RAIO * 2, RAIO * 2))
    vermelhos = 0
    for r, g, b in img.getdata():
        if r > 200 and g < 90 and 30 < b < 130:  # vermelho do TikTok
            vermelhos += 1
    return vermelhos

webbrowser.open('https://www.tiktok.com/@oreidosites')
sleep(6)
pyautogui.click(171, 533, duration=1)  # abre o primeiro vídeo
sleep(4)

contador = 0

while True:
    vermelhos = esta_curtido()
    print(f"Vídeo {contador + 1}: {vermelhos} pixels vermelhos")

    if vermelhos < 30:  # pouco vermelho = não curtido
        pyautogui.click(BOTAO_X, BOTAO_Y, duration=random.uniform(0.5, 1.2))
        print("  -> curtido")
        sleep(random.uniform(1, 2))
    else:
        print("  -> já estava curtido, pulando")

    contador += 1
    pyautogui.press("down")
    sleep(random.uniform(3, 7))