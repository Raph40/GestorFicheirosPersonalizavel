import re
import shutil
import tkinter as tk
from tkinter import messagebox
from pathlib import Path
from tkinter import filedialog

def selecionar_pasta():
    caminho = filedialog.askdirectory(title="Selecione uma pasta")

    if caminho:
        entrada_caminho.delete(0, tk.END)
        entrada_caminho.insert(0, caminho)

def organizacaoManual(caminho):
    try:
        caminho_ficheiro = Path(caminho)
        for i in caminho_ficheiro.iterdir():
            if i.is_file():
                tipo = i.suffix.upper()
                tipo_regex = re.sub(r"\.", "", tipo)
                caminho_tipo = Path(rf"{caminho_ficheiro}\{tipo_regex}")
                if not caminho_tipo.is_dir():
                    caminho_tipo.mkdir(parents=True, exist_ok=True)
                    shutil.move(i, caminho_tipo)
                else:
                    shutil.move(i, caminho_tipo)

        messagebox.showinfo("Sucesso", "O ficheiro foi processado com sucesso!")
    except Exception as e:
        messagebox.showerror("Erro", f"Ocorreu um erro: {e}")


interface = tk.Tk()
interface.title("Selecionador de Pasta")
interface.geometry("600x100")

frame = tk.Frame(interface)
frame.pack(fill="x", padx=10, pady=20)

entrada_caminho = tk.Entry(frame, font=("Arial", 10))
entrada_caminho.pack(side="left", fill="x", expand=True, padx=(0, 10))

botao_procurar = tk.Button(
    frame, text="Selecionar Pasta...", command=selecionar_pasta
)
botao_procurar.pack(side="right")

botao_organizar = tk.Button(frame, text="Organizar", command=lambda: organizacaoManual(entrada_caminho.get()))
botao_organizar.pack(side="right")

interface.mainloop()


