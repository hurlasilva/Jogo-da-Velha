import tkinter as tk
from tkinter import messagebox


class JogoDaVelha:
    def __init__(self, janela):
        self.janela = janela
        self.janela.title("Jogo da Velha")
        self.janela.resizable(False, False)

        self.jogador_atual = "X"
        self.tabuleiro = [["" for _ in range(3)] for _ in range(3)]
        self.botoes = []

        self.criar_interface()

    def criar_interface(self):
        frame = tk.Frame(self.janela)
        frame.pack(padx=10, pady=10)

        for linha in range(3):
            linha_botoes = []
            for coluna in range(3):
                botao = tk.Button(
                    frame,
                    text="",
                    font=("Arial", 24),
                    width=5,
                    height=2,
                    command=lambda l=linha, c=coluna: self.jogar(l, c)
                )
                botao.grid(row=linha, column=coluna)
                linha_botoes.append(botao)
            self.botoes.append(linha_botoes)

        self.label = tk.Label(
            self.janela,
            text=f"Vez do jogador: {self.jogador_atual}",
            font=("Arial", 14)
        )
        self.label.pack(pady=10)

        self.botao_reiniciar = tk.Button(
            self.janela,
            text="Reiniciar",
            font=("Arial", 12),
            command=self.reiniciar
        )
        self.botao_reiniciar.pack(pady=5)

    def jogar(self, linha, coluna):
        if self.tabuleiro[linha][coluna] != "":
            return

        self.tabuleiro[linha][coluna] = self.jogador_atual
        self.botoes[linha][coluna]["text"] = self.jogador_atual

        if self.verificar_vitoria():
            messagebox.showinfo("Fim de jogo", f"Jogador {self.jogador_atual} venceu!")
            self.desabilitar_tabuleiro()
            return

        if self.verificar_empate():
            messagebox.showinfo("Fim de jogo", "Empate!")
            self.desabilitar_tabuleiro()
            return

        self.trocar_jogador()

    def trocar_jogador(self):
        if self.jogador_atual == "X":
            self.jogador_atual = "O"
        else:
            self.jogador_atual = "X"

        self.label.config(text=f"Vez do jogador: {self.jogador_atual}")

    def verificar_vitoria(self):
        t = self.tabuleiro

        # Linhas
        for linha in t:
            if linha[0] == linha[1] == linha[2] != "":
                return True

        # Colunas
        for coluna in range(3):
            if t[0][coluna] == t[1][coluna] == t[2][coluna] != "":
                return True

        # Diagonais
        if t[0][0] == t[1][1] == t[2][2] != "":
            return True

        if t[0][2] == t[1][1] == t[2][0] != "":
            return True

        return False

    def verificar_empate(self):
        for linha in self.tabuleiro:
            for casa in linha:
                if casa == "":
                    return False
        return True

    def desabilitar_tabuleiro(self):
        for linha in self.botoes:
            for botao in linha:
                botao.config(state="disabled")

    def reiniciar(self):
        self.jogador_atual = "X"
        self.label.config(text=f"Vez do jogador: {self.jogador_atual}")

        self.tabuleiro = [["" for _ in range(3)] for _ in range(3)]

        for linha in self.botoes:
            for botao in linha:
                botao.config(text="", state="normal")


class Aplicacao:
    def __init__(self):
        self.janela = tk.Tk()
        self.jogo = JogoDaVelha(self.janela)

    def executar(self):
        self.janela.mainloop()


if __name__ == "__main__":
    app = Aplicacao()
    app.executar()