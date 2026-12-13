<div align="center">

# 🤖 BootTkTk

**Automação de interface gráfica em Python que detecta o estado de um botão pela cor dos pixels.**

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)
![PyAutoGUI](https://img.shields.io/badge/PyAutoGUI-FF7A00?style=for-the-badge)
![Status](https://img.shields.io/badge/status-conclu%C3%ADdo-2EA44F?style=for-the-badge)

</div>

---

> [!WARNING]
> Projeto **educacional**, para estudo e testes locais. Automatizar interações em plataformas externas pode violar os termos de uso e causar limitação ou bloqueio de conta. Use apenas em contas e ambientes autorizados.

## 📌 Sobre

O BootTkTk é um projeto de estudo sobre automação de desktop. O script abre um perfil no navegador, analisa uma pequena região da tela para saber se o botão de curtir já está vermelho e só clica quando ainda não está curtido.

## ✨ O que o projeto faz

- Rastreia as coordenadas do mouse em tempo real (`mouse-tracker.py`);
- Abre uma página no navegador e o primeiro vídeo do perfil;
- Captura uma região da tela e conta os pixels vermelhos;
- Clica no botão apenas se o vídeo ainda não estiver curtido;
- Avança para o próximo vídeo com a seta para baixo;
- Usa intervalos aleatórios entre as ações;
- Encerra com segurança pelo fail-safe do PyAutoGUI.

## 📁 Arquivos

| Arquivo | Descrição |
|---|---|
| `app.py` | Automação principal: detecta o estado do botão e clica quando necessário. |
| `mouse-tracker.py` | Mostra no terminal as coordenadas atuais do mouse. |

## 🚀 Como usar

```bash
git clone https://github.com/jpedro-swe/BootTkTk.git
cd BootTkTk

python -m venv .venv
source .venv/bin/activate        # Linux/macOS
.venv\Scripts\activate           # Windows

pip install pyautogui
```

Descubra as coordenadas da sua tela e depois execute:

```bash
python mouse-tracker.py
python app.py
```

## 🎛️ Configuração

As coordenadas dependem da resolução, do zoom e da posição da janela. Ajuste no topo do `app.py`:

```python
BOTAO_X, BOTAO_Y = 599, 821   # centro do botão de curtir
RAIO = 20                      # metade do lado da região analisada
```

Use o `mouse-tracker.py` para encontrar os valores certos na sua máquina. O clique que abre o primeiro vídeo (`171, 533`) também precisa ser recalibrado.

## 🛑 Como parar

- Mova o mouse rapidamente para o **canto superior esquerdo da tela** (fail-safe);
- Ou pressione `Ctrl + C` no terminal.

## ⚠️ Limitações

- As coordenadas são fixas e funcionam só no layout em que foram ajustadas;
- A detecção por cor pode gerar falsos positivos;
- Mudanças no site podem quebrar o fluxo.

## 👤 Autor

Desenvolvido por [jpedro-swe](https://github.com/jpedro-swe).
