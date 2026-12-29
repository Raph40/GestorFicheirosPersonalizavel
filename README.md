# Gestor de Ficheiros Personalizável

Aplicação de ambiente de trabalho, feita em Python, que organiza os ficheiros de uma pasta em subpastas de acordo com a extensão.

> [!WARNING]
> A aplicação **move** ficheiros e não tem opção para anular. Experimenta primeiro numa pasta de testes e não carregues em "Organizar" com o campo do caminho vazio, porque organiza a pasta a partir da qual o programa foi executado.

## Funcionalidades

- Seleção da pasta através de uma janela, ou escrevendo o caminho
- Organização dos ficheiros por extensão, num só clique
- Criação automática das subpastas em falta
- Mensagem de sucesso ou de erro no fim

## Exemplo

```text
Antes                    Depois
Transferencias/          Transferencias/
├── foto.jpg             ├── JPG/
├── notas.txt            │   └── foto.jpg
└── relatorio.pdf        ├── PDF/
                         │   └── relatorio.pdf
                         └── TXT/
                             └── notas.txt
```

Só são organizados os ficheiros que estão diretamente na pasta escolhida. As subpastas não são alteradas.

## Requisitos

- Windows
- Python 3 com Tkinter (incluído por omissão no instalador oficial para Windows)

Não é preciso instalar mais nada: o programa usa apenas a biblioteca padrão do Python.

## Como executar

```bash
git clone https://github.com/Raph40/GestorFicheirosPersonalizavel.git
cd GestorFicheirosPersonalizavel
python main.py
```

Depois:

1. Carrega em **Selecionar Pasta...**
2. Confirma o caminho
3. Carrega em **Organizar**

## Estrutura

```text
GestorFicheirosPersonalizavel/
├── main.py             # Interface e lógica de organização
├── requirements.txt
└── DockerFile
```

## Limitações conhecidas

- Foi pensada para Windows, porque os caminhos das subpastas são construídos com `\`.
- Um ficheiro sem extensão interrompe a organização com um erro.
- Se já existir um ficheiro com o mesmo nome no destino, a organização é interrompida.
- Quando há um erro, os ficheiros movidos até esse momento ficam nas subpastas.
- O `DockerFile` não permite usar a interface gráfica sem configuração adicional.

## Próximos passos

- [ ] Validar o caminho antes de organizar
- [ ] Construir os caminhos com `pathlib`, para funcionar noutros sistemas
- [ ] Tratar ficheiros sem extensão e nomes repetidos
- [ ] Permitir personalizar as regras de organização
- [ ] Limpar o `requirements.txt`

## Licença

Este repositório não contém um ficheiro `LICENSE`. Não está, por isso, especificada uma licença para a utilização, modificação ou distribuição do código-fonte.
