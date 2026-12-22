# scripts-computer-vision

Scripts Python usados no preparo das imagens, no treinamento da YOLOv8 e na predição de reatores em fotos aéreas de subestações.

O repositório **não inclui** o arquivo `best.pt`. Para rodar a predição, adicione o seu próprio peso treinado.

## O que você precisa adicionar

- **`best.pt`**: peso YOLO treinado por você, com a classe `reator`.
- Coloque o arquivo na pasta deste repositório, com o nome exato `best.pt`.
- Os scripts de predição leem `best.pt` a partir dessa pasta.

## Scripts

| Arquivo | Função |
| --- | --- |
| `rename-file.py` | Renomeia fotos no padrão `IMG (n).JPG` para `IMG_0n.JPG`. Ajuste `path_file` e o intervalo de índices antes de executar. |
| `split-images.py` | Divide cada foto em recortes. Ajuste o caminho base e o intervalo de imagens. Depende do pacote `split_image`. |
| `runLabelImg.py` | Abre o LabelImg para marcar as caixas dos reatores. Ajuste os caminhos do LabelImg e do Python. |
| `config.yaml` | Configuração do dataset para o treino. Atualize `path`, `train` e `val` para as pastas locais. A classe `reator` está no índice 15. Depois da marcação, organize imagens e labels no formato YOLO. |
| `yolov8Script.py` | Treina a YOLOv8 por 300 épocas com `config.yaml`. Ao final, o Ultralytics grava o melhor peso em `runs/detect/train/weights/best.pt`. |
| `predicao-modelo.py` | Aplica o `best.pt` local em `teste3.JPG` e salva a imagem com as caixas. |
| `aplicar-pasta.py` | Aplica o `best.pt` local em `img.JPG` e imprime as caixas normalizadas. |

## Como treinar e gerar o seu best.pt

1. Prepare o dataset e ajuste `config.yaml`.
2. Execute:

```bash
pip install ultralytics
python yolov8Script.py
```

3. Copie o peso gerado para a pasta do repositório:

```bash
cp runs/detect/train/weights/best.pt ./best.pt
```

## Como predizer com o seu best.pt

```bash
pip install ultralytics opencv-python
python predicao-modelo.py
```

Se `best.pt` não estiver na pasta, o script encerra e pede para você adicionar o arquivo.
