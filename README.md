# BootTkTk

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![Interface](https://img.shields.io/badge/GUI%2FDesktop-Tkinter%20%7C%20PyAutoGUI-orange)
![Status](https://img.shields.io/badge/status-em%20desenvolvimento-yellow)

**BootTkTk** é um projeto experimental em Python para estudo de automação de interface gráfica no navegador, detecção visual de elementos na tela e interação por coordenadas.

O repositório reúne exemplos práticos usando `pyautogui` e `webbrowser`, incluindo uma ferramenta para localizar posições do mouse e uma automação que tenta identificar se um vídeo já está curtido antes de realizar uma ação.

> [!WARNING]
> Este projeto é destinado a fins educacionais e testes locais. Interações automatizadas podem violar os termos de uso de plataformas externas e gerar limitações ou bloqueios de conta. Use somente em contas e ambientes autorizados, nunca para spam, abuso ou automação em larga escala.

## Visao geral

Os scripts demonstram conceitos como:

- Abertura automatizada de paginas no navegador;
- Controle de mouse e teclado;
- Captura de uma região da tela;
- Analise simples de cores por pixels;
- Uso de coordenadas fixas para localizar botoes;
- Execucao continua com falhas maxima de seguranca do PyAutoGUI.

## Arquivos

| Arquivo | Descricao |
|---|---|
| `mouse-tracker.py` | Exibe continuamente as coordenadas atuais do mouse no terminal. |
| `app.py` | Contem exemplos de login e de controle visual em um perfil do TikTok. |

## Requisitos

- Python 3.10 ou superior;
- Pip instalado;
- Ambiente grafico de desktop;
- Navegador web;
- Permissoes do sistema para captura de tela e controle do mouse.

## Instalacao

Clone o repositorio:

```bash
git clone https://github.com/jpedro-swe/BootTkTk.git
cd BootTkTk
```

Crie e ative um ambiente virtual:

```bash
python -m venv .venv
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Instale a dependencia:

```bash
python -m pip install --upgrade pip
python -m pip install pyautogui
```

## Como usar

### Localizar coordenadas

Execute o rastreador:

```bash
python mouse-tracker.py
```

Mova o mouse sobre os elementos desejados e use os valores exibidos no terminal para configurar os scripts. Pressione `Ctrl+C` para encerrar.

### Executar o exemplo principal

```bash
python app.py
```

As coordenadas atuais foram ajustadas para uma resolucao e layout especificos do navegador. Em outra maquina, voce precisara recalibrar os pontos em `app.py`.

Para o script de perfil, a configuracao fica nas primeiras linhas de `app.py`:

```python
BOTAO_X, BOTAO_Y = 599, 821
RAIO = 20
```

- `BOTAO_X` e `BOTAO_Y`: coordenadas do botao visualizado na tela;
- `RAIO`: tamanho da area capturada para detectar a cor vermelha;
- `431, 533`: coordenadas usadas para abrir o primeiro video;
- `down`: tecla usada para avancar para o proximo video.

## Seguranca integrada

O exemplo ativa a medida de seguranca do PyAutoGUI:

```python
pyautogui.FAILSAFE = True
```

Movendo o ponteiro do mouse rapidamente para o canto superior esquerdo da tela, o PyAutoGUI interrompe a execucao.

## Adaptacao e configuracao

Os scripts dependem diretamente da resolucao, escala da tela, zoom do navegador e posicao da janela. Para ajustar:

1. Abra a pagina em tamanho de janela conhecido.
2. Execute `mouse-tracker.py`.
3. Passe o mouse sobre o elemento desejado.
4. Substitua os valores das coordenadas no script.
5. Ajuste o tamanho da captura e os limites de cor, se necessario.
6. Teste primeiro com interacoes desativadas ou em ambiente controlado.

## Limites conhecidos

- Coordenadas nao acompanham responsividade ou reorganizacao da interface;
- O reconhecimento por cor pode gerar falsos positivos;
- A demora de carregamento pode variar por conexao;
- Alteracoes no site podem quebrar o fluxo;
- Alguns sistemas operacionais exigem permissoes especiais de acessibilidade;
- O projeto nao possui interface grafica completa nem configuracao persistente.

## Contribuicao

Contribuicoes sao bem-vindas. Ao contribuir:

1. Crie uma nova branch;
2. Mantenha o codigo simples e organizado;
3. Evite credenciais e dados pessoais no codigo;
4. Teste o script em um ambiente local;
5. Abra um Pull Request descrevendo a alteracao.

## Licenca

Nenhuma licenca foi definida neste repositorio. Para uso, copia, modificacao ou distribuicao, consulte o autor antes de utilizar o projeto.

## Autor

Desenvolvido por [jpedro-swe](https://github.com/jpedro-swe).
