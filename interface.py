import tkinter as tk
from tkinter import ttk, messagebox
from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import requests
import time

# Importações do projeto
from portfolio import Portfolio
from sentiment_analyzer import SentimentAnalyzer
from db_manager import carregar_moedas, salvar_moeda, excluir_moeda
from price_predictor import mix_previsao, PricePredictor

from api_manager import APIManager
from config import DEMO

class Interface:
    """
    Classe principal que constrói a Interface Gráfica (GUI).
    Possui 3 colunas (esquerda, centro, direita),
    telas para Portfólio, Análise de Sentimentos, etc.
    """
    def __init__(self):
        self.portfolio = Portfolio()
        self.sentiment_analyzer = SentimentAnalyzer()
        self.root = tk.Tk()
        self.root.title("Gerenciador de Portfólio de Criptomoedas" + (" — DEMONSTRAÇÃO | Dados fictícios" if DEMO else ""))
        self.root.geometry("1200x800")
        self.current_frame = None

        # Estilo de botões (ttk)
        self.estilo_botoes = ttk.Style()
        self.estilo_botoes.theme_use("default")
        self.estilo_botoes.configure(
            "RoundedButton.TButton",
            background="#cccccc",
            foreground="black",
            font=("Arial", 12, "bold"),
            padding=10,
            borderwidth=2,
            relief="solid"
        )
        self.estilo_botoes.map(
            "RoundedButton.TButton",
            foreground=[('active', 'white')],
            background=[('active', '#666666')]
        )

        # Carrega moedas do banco e adiciona ao portfólio
        moedas = carregar_moedas()
        for m in moedas:
            preco_atual = APIManager.obter_preco(m["nome"].lower()) or 0.0
            self.portfolio.adicionar_moeda(
                m["nome"], 
                m["quantidade"], 
                m["preco_compra"], 
                preco_atual
            )

        # Monta interface inicial
        self.setup_interface()

    def setup_interface(self):
        """
        Cria o frame principal, barra superior e 3 colunas:
         - esquerda (tabela de criptos),
         - centro (pizza + resumo),
         - direita (botões).
        """
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg="white")
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        # Barra superior
        self.criar_barra_superior(self.current_frame, ativo="principal")

        main_frame = tk.Frame(self.current_frame, bg="white")
        main_frame.pack(fill=tk.BOTH, expand=True)

        # Dividimos em 3 colunas
        main_frame.columnconfigure(0, weight=1)  # Esquerda
        main_frame.columnconfigure(1, weight=1)  # Centro
        main_frame.columnconfigure(2, weight=1)  # Direita

        # Substituindo "pink" por cinza claro (#f0f0f0)
        left_col = tk.Frame(main_frame, bg="#f0f0f0")
        left_col.grid(row=0, column=0, sticky="nsew", padx=150, pady=10)

        center_col = tk.Frame(main_frame, bg="white")
        center_col.grid(row=0, column=1, sticky="nsew", padx=10, pady=10)

        right_col = tk.Frame(main_frame, bg="white")
        right_col.grid(row=0, column=2, sticky="nsew", padx=10, pady=10)

        # Título na esquerda
        tk.Label(
            left_col,
            text="Preço das Principais Criptomoedas (USD)",
            bg="#f0f0f0",
            font=("Arial", 16, "bold")
        ).pack(pady=10)

        # Criptos (nome, preço, gráfico)
        self.criar_tabela_criptos(left_col)
        # Pizza + Resumo
        self.criar_grafico_pizza(center_col)
        self.criar_resumo_investimento(center_col)
        # Botões
        self.criar_botoes_centrais(right_col)

    def criar_barra_superior(self, parent, ativo="principal"):
        """
        Cria a barra superior com botões de navegação.
        'ativo' indica qual aba está selecionada.
        """
        top_frame = tk.Frame(parent, bg="black", height=120)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        def bg_if_active(current):
            return "#333333" if ativo == current else "black"

        tk.Button(
            top_frame,
            text="Página Principal",
            bg=bg_if_active("principal"),
            fg="yellow",
            font=("Arial", 13, "bold"),
            relief="flat",
            command=self.setup_interface
        ).pack(side=tk.LEFT, padx=45, pady=30)

        tk.Button(
            top_frame,
            text="Ver Portfólio",
            bg=bg_if_active("portfolio"),
            fg="yellow",
            font=("Arial", 13, "bold"),
            relief="flat",
            command=self.mostrar_portfolio
        ).pack(side=tk.LEFT, padx=45, pady=30)

        tk.Button(
            top_frame,
            text="Análise de Sentimentos",
            bg=bg_if_active("sentimentos"),
            fg="yellow",
            font=("Arial", 13, "bold"),
            relief="flat",
            command=self.mostrar_analise_sentimentos
        ).pack(side=tk.LEFT, padx=45, pady=30)

        tk.Button(
            top_frame,
            text="Análise de Previsão",
            bg=bg_if_active("previsao"),
            fg="yellow",
            font=("Arial", 13, "bold"),
            relief="flat",
            command=self.mostrar_previsao
        ).pack(side=tk.LEFT, padx=45, pady=30)

    def criar_tabela_criptos(self, parent):
        """
        Monta a tabela (Nome, Preço, Gráfico) dentro do frame 'parent'.
        Substituímos rosa ('pink') por cinza claro '#f0f0f0'.
        """
        header_frame = tk.Frame(parent, bg="#f0f0f0")
        header_frame.pack(anchor="nw")

        tk.Label(
            header_frame,
            text="Nome",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        ).grid(row=0, column=0, padx=20, sticky="w")

        tk.Label(
            header_frame,
            text="Preço (USD)",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        ).grid(row=0, column=1, padx=20, sticky="w")

        tk.Label(
            header_frame,
            text="Gráfico (7d)",
            font=("Arial", 12, "bold"),
            bg="#f0f0f0"
        ).grid(row=0, column=2, padx=20, sticky="w")

        moedas = ["bitcoin", "ethereum", "tether", "xrp", "solana"]
        for i, moeda_id in enumerate(moedas, start=1):
            preco = APIManager.obter_preco(moeda_id) or 0.0
            historico = APIManager.obter_preco_historico(moeda_id) or []

            tk.Label(
                header_frame,
                text=moeda_id.upper(),
                font=("Arial", 12),
                bg="#f0f0f0"
            ).grid(row=i, column=0, padx=20, pady=5, sticky="w")

            tk.Label(
                header_frame,
                text=f"${preco:,.2f}",
                font=("Arial", 12),
                fg="black",
                bg="#f0f0f0"
            ).grid(row=i, column=1, padx=20, pady=5, sticky="w")

            graph_frame = tk.Frame(header_frame, bg="#f0f0f0")
            graph_frame.grid(row=i, column=2, padx=20, pady=5)

            if moeda_id == "tether":
                self.criar_linha_reta(graph_frame)
            else:
                self.criar_grafico_linha(graph_frame, historico, ajustar_range=True)

    def criar_grafico_pizza(self, parent):
        """
        Cria gráfico pizza (Lucro vs Prejuízo),
        com 'Lucro Sobre Investimento' em negrito.
        """
        pizza_frame = tk.Frame(parent, bg="white")
        pizza_frame.pack(pady=20)

        lucro, prejuizo = self.portfolio.calcular_lucro_prejuizo()
        total = lucro + prejuizo

        fig = Figure(figsize=(3, 3), dpi=100)
        ax = fig.add_subplot(111)
        labels = ["Lucro", "Prejuízo"]
        sizes = [lucro / total * 100 if total else 50,
                 prejuizo / total * 100 if total else 50]
        colors = ["darkgreen", "red"]

        # Título em negrito
        ax.set_title("Lucro Sobre Investimento", fontweight="bold", fontsize=12, color="black")

        ax.pie(
            sizes,
            labels=labels,
            colors=colors,
            autopct="%1.1f%%",
            startangle=90,
            wedgeprops={"width": 0.3}
        )

        canvas = FigureCanvasTkAgg(fig, master=pizza_frame)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def criar_resumo_investimento(self, parent):
        """
        Mostra valor total investido e lucros de hoje.
        """
        resumo_frame = tk.Frame(parent, bg="white")
        resumo_frame.pack(pady=20)

        total_investido = self.portfolio.calcular_total_investido()
        lucro, prejuizo = self.portfolio.calcular_lucro_prejuizo()

        tk.Label(
            resumo_frame,
            text=f"Valor Total de Investimento: ${total_investido:,.2f}",
            bg="white",
            font=("Arial", 12)
        ).pack(anchor="w")
        tk.Label(
            resumo_frame,
            text=f"Lucros de Hoje: ${lucro - prejuizo:,.2f}",
            bg="white",
            font=("Arial", 12)
        ).pack(anchor="w")

    def criar_botoes_centrais(self, parent):
        """
        Botões na coluna da direita: Adicionar Moedas, Atualizar, Sair.
        """
        btn_frame = tk.Frame(parent, bg="white")
        btn_frame.pack(anchor="n", pady=10)

        ttk.Button(
            btn_frame,
            text="Adicionar Moedas",
            style="RoundedButton.TButton",
            command=self.formulario_adicionar
        ).pack(padx=5, pady=5, fill=tk.X)

        ttk.Button(
            btn_frame,
            text="Atualizar Gráfico",
            style="RoundedButton.TButton",
            command=self.atualizar_graficos
        ).pack(padx=5, pady=5, fill=tk.X)

        ttk.Button(
            btn_frame,
            text="Sair",
            style="RoundedButton.TButton",
            command=self.root.quit
        ).pack(padx=5, pady=5, fill=tk.X)

    def criar_grafico_linha(self, parent, historico, ajustar_range=False):
        """
        Cria um gráfico de linha pequeno com 'historico'.
        Se ajustar_range=True, define min e max do eixo Y baseado no histórico.
        """
        fig = Figure(figsize=(3, 1.5), dpi=80)
        ax = fig.add_subplot(111)
        ax.plot(historico, color="green", linewidth=2)
        ax.axis("off")

        if ajustar_range and historico:
            minimo = min(historico)
            maximo = max(historico)
            ax.set_ylim(minimo * 0.95, maximo * 1.05)

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def criar_linha_reta(self, parent):
        """
        Caso seja stablecoin (ex.: tether), desenha linha reta
        para indicar pouca variação.
        """
        fig = Figure(figsize=(3, 1.5), dpi=80)
        ax = fig.add_subplot(111)
        ax.plot([1, 1, 1, 1, 1], color="green", linewidth=2)
        ax.axis("off")

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack()

    def atualizar_graficos(self):
        """
        Reconstrói a interface para atualizar dados.
        """
        self.setup_interface()

    def mostrar_portfolio(self):
        """
        Mostra a tela de Portfólio em um TreeView.
        """
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg="white")
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        self.criar_barra_superior(self.current_frame, ativo="portfolio")

        tk.Label(
            self.current_frame,
            text="Portfólio de Criptomoedas",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=10)

        tree = ttk.Treeview(
            self.current_frame,
            columns=("ID", "Nome", "Quantidade", "Preço Compra", "Preço Atual", "Lucro (%)", "Lucro ($)")
        )
        tree.column("ID", width=0, stretch=tk.NO)
        tree.heading("ID", text="")
        tree.heading("Nome", text="Nome")
        tree.heading("Quantidade", text="Quantidade")
        tree.heading("Preço Compra", text="Preço Compra")
        tree.heading("Preço Atual", text="Preço Atual")
        tree.heading("Lucro (%)", text="Lucro (%)")
        tree.heading("Lucro ($)", text="Lucro ($)")
        tree["show"] = "headings"

        # Recarrega as moedas do banco
        moedas = carregar_moedas()
        self.portfolio.moedas = []
        for m in moedas:
            preco_atual = APIManager.obter_preco(m["nome"].lower()) or 0.0
            self.portfolio.adicionar_moeda(
                m["nome"],
                m["quantidade"],
                m["preco_compra"],
                preco_atual
            )

        # Preenche a TreeView
        for moeda, db_moeda in zip(self.portfolio.listar_moedas(), moedas):
            preco_atual = moeda["preco_atual"]
            lucro_percentual = (
                (preco_atual - moeda["preco_compra"]) / moeda["preco_compra"] * 100
                if moeda["preco_compra"] != 0 else 0
            )
            lucro_valor = (preco_atual - moeda["preco_compra"]) * moeda["quantidade"]
            tree.insert("", tk.END, values=(
                db_moeda["id"],
                moeda["nome"],
                moeda["quantidade"],
                f"${moeda['preco_compra']:,.2f}",
                f"${preco_atual:,.2f}",
                f"{lucro_percentual:.2f}%",
                f"${lucro_valor:,.2f}"
            ))

        tree.pack(fill=tk.BOTH, expand=True)

        def excluir_moeda_selecionada():
            item = tree.selection()
            if not item:
                messagebox.showerror("Erro", "Selecione uma moeda para excluir.")
                return
            id_moeda = tree.item(item)["values"][0]
            excluir_moeda(id_moeda)
            tree.delete(item)
            messagebox.showinfo("Sucesso", "Moeda excluída com sucesso!")

        btn_frame = tk.Frame(self.current_frame, bg="white")
        btn_frame.pack(pady=10)

        tk.Button(btn_frame, text="Excluir Moeda", command=excluir_moeda_selecionada).pack()

    def formulario_adicionar(self):
        """
        Abre uma janela para adicionar nova moeda ao portfólio.
        """
        adicionar_window = tk.Toplevel(self.root)
        adicionar_window.title("Adicionar Moeda ao Portfólio")
        adicionar_window.geometry("500x400")

        moedas_disponiveis = [
            "Bitcoin (BTC)", "Ethereum (ETH)", "Tether (USDT)", "Solana (SOL)", "BNB (BNB)",
            "XRP (XRP)", "Dogecoin (DOGE)", "Cardano (ADA)", "Tron (TRX)", "Avalanche (AVAX)"
        ]

        tk.Label(adicionar_window, text="Adicionar Moeda ao Portfólio", font=("Arial", 16, "bold")).pack(pady=10)

        tk.Label(adicionar_window, text="Nome da Moeda:").pack(anchor="w", padx=20, pady=5)
        moeda_combobox = ttk.Combobox(adicionar_window, values=moedas_disponiveis, state="readonly")
        moeda_combobox.pack(fill="x", padx=20)

        preco_label = tk.Label(adicionar_window, text="Preço Atual da Moeda: $0.00", font=("Arial", 12))
        preco_label.pack(anchor="w", padx=20, pady=5)

        def atualizar_preco(event):
            """
            Ao escolher a moeda, busca o preço atual na API e exibe.
            """
            moeda_selecionada = moeda_combobox.get().split(" ")[0].lower()
            preco_atual = APIManager.obter_preco(moeda_selecionada)
            if preco_atual is not None:
                preco_label.config(text=f"Preço Atual da Moeda: ${preco_atual:,.2f}")
            else:
                preco_label.config(text="Erro ao buscar preço.")

        moeda_combobox.bind("<<ComboboxSelected>>", atualizar_preco)

        tk.Label(adicionar_window, text="Quantidade:").pack(anchor="w", padx=20, pady=5)
        quantidade_entry = tk.Entry(adicionar_window)
        quantidade_entry.pack(fill="x", padx=20)

        tk.Label(adicionar_window, text="Preço de Compra:").pack(anchor="w", padx=20, pady=5)
        preco_entry = tk.Entry(adicionar_window)
        preco_entry.pack(fill="x", padx=20)

        def adicionar_moeda():
            """
            Salva a nova moeda no portfólio e no banco.
            """
            moeda = moeda_combobox.get()
            if not moeda:
                messagebox.showerror("Erro", "Por favor, selecione uma moeda.")
                return

            try:
                qtd = float(quantidade_entry.get())
                pcompra = float(preco_entry.get())
                nome_moeda = moeda.split(" ")[0]

                preco_atual_str = preco_label.cget("text").split("$")[1].replace(",", "").strip()
                preco_atual = float(preco_atual_str)

                self.portfolio.adicionar_moeda(nome_moeda, qtd, pcompra, preco_atual)
                salvar_moeda(nome_moeda, qtd, pcompra)

                messagebox.showinfo("Sucesso", f"Moeda {moeda} adicionada com sucesso!")
                self.setup_interface()
                adicionar_window.destroy()
            except ValueError:
                messagebox.showerror("Erro", "Por favor, insira valores válidos.")

        ttk.Button(
            adicionar_window,
            text="Adicionar",
            style="RoundedButton.TButton",
            command=adicionar_moeda
        ).pack(pady=20)

    def mostrar_analise_sentimentos(self):
        """
        Constrói a página de Análise de Sentimentos,
        mas chama popup só depois que a página já foi exibida (através de after).
        """
        # 1) Destrói frame anterior, constrói a nova página
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg="white")
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        self.criar_barra_superior(self.current_frame, ativo="sentimentos")

        tk.Label(
            self.current_frame,
            text="Análise de Sentimentos de Crescimento/Queda de Mercado",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=10)

        frame_grafico = tk.Frame(self.current_frame, bg="white")
        frame_grafico.pack()

        # Exibe termômetro inicial (0)
        self.criar_barra_termometro(frame_grafico, sentiment_score=0)

        label_sentimento_geral = tk.Label(
            frame_grafico,
            text="Sentimento Geral: -- %",
            font=("Arial", 12, "bold"),
            bg="white"
        )
        label_sentimento_geral.pack(pady=10)

        frame_tabela = tk.Frame(self.current_frame, bg="white")
        frame_tabela.pack(pady=10, fill=tk.BOTH, expand=True)

        tk.Label(
            frame_tabela,
            text="Criptomoedas Mais Faladas",
            font=("Arial", 12, "bold"),
            bg="white"
        ).pack(pady=5)

        columns = ("Criptomoeda", "Sentimento", "Porcentagem")
        tree = ttk.Treeview(frame_tabela, columns=columns, show="headings")
        tree.heading("Criptomoeda", text="Criptomoeda")
        tree.heading("Sentimento", text="Sentimento")
        tree.heading("Porcentagem", text="Porcentagem")
        tree.pack(fill=tk.BOTH, expand=True)

        # Inicial
        for cripto in ["BTC", "ETH", "SOL", "XRP"]:
            tree.insert("", tk.END, values=(cripto, "Neutro", "0.00%"))

        frame_noticias = tk.Frame(self.current_frame, bg="white")
        frame_noticias.pack(pady=10, fill=tk.BOTH, expand=True)

        tk.Label(frame_noticias, text="Principais Notícias de Hoje", font=("Arial", 12, "bold"), bg="white").pack(pady=5)

        noticias_texto = tk.Text(frame_noticias, height=6, wrap="word", font=("Arial", 10), bg="white", fg="black")
        noticias_texto.pack(fill=tk.BOTH, expand=True)

        # Carrega notícias iniciais
        try:
            titulos_noticias = self.sentiment_analyzer.buscar_titulos_noticias()
            if titulos_noticias:
                noticias_texto.insert("1.0", "\n".join(f"• {titulo}" for titulo in titulos_noticias))
            else:
                noticias_texto.insert("1.0", "Nenhuma notícia disponível.")
        except Exception as e:
            print(f"Erro ao carregar notícias: {e}")
            noticias_texto.insert("1.0", "Erro ao carregar notícias.")

        # 2) Define popup e atualização de dados
        def exibir_popup():
            """
            Mostra pop-up depois que a página já foi exibida.
            """
            wait_window = tk.Toplevel(self.root)
            wait_window.title("Aguarde")
            wait_window.lift()
            wait_window.attributes("-topmost", True)

            tk.Label(
                wait_window,
                text="Atualizando dados, aguarde alguns segundos...",
                font=("Arial", 11)
            ).pack(padx=20, pady=20)

            wait_window.update()
            time.sleep(2)
            wait_window.destroy()
            atualizar_dados()

        def atualizar_dados():
            """
            Busca dados reais de SentimentAnalyzer, atualiza barra, tabela e notícias.
            """
            try:
                resultados = self.sentiment_analyzer.run_analysis()
                positivo = resultados["Positivo"]
                negativo = resultados["Negativo"]

                total_porcentagens = 0
                total_criptos = 0

                for item in tree.get_children():
                    tree.delete(item)

                for cripto in set(positivo.keys()).union(negativo.keys()):
                    pos_count = positivo.get(cripto, 0)
                    neg_count = negativo.get(cripto, 0)
                    tot = pos_count + neg_count
                    if tot > 0:
                        perc = (pos_count / tot) * 100
                        sent = "Positivo" if pos_count > neg_count else "Negativo"
                    else:
                        perc = 0
                        sent = "Neutro"

                    total_porcentagens += perc
                    total_criptos += 1

                    tree.insert("", tk.END, values=(cripto, sent, f"{perc:.2f}%"))

                sentimento_geral = round(total_porcentagens / total_criptos, 2) if total_criptos > 0 else 0

                # Recria barra
                for widget in frame_grafico.winfo_children():
                    widget.destroy()
                self.criar_barra_termometro(frame_grafico, sentiment_score=sentimento_geral)
                label_sentimento_geral.config(text=f"Sentimento Geral: {sentimento_geral:.2f}%")

                # Notícias atualizadas
                for widget in frame_noticias.winfo_children():
                    if isinstance(widget, tk.Text):
                        widget.delete("1.0", tk.END)
                try:
                    titulos_noticias = self.sentiment_analyzer.buscar_titulos_noticias()
                    if titulos_noticias:
                        noticias_texto.insert("1.0", "\n".join(f"• {titulo}" for titulo in titulos_noticias))
                    else:
                        noticias_texto.insert("1.0", "Nenhuma notícia disponível.")
                except Exception as e:
                    print(f"Erro ao atualizar notícias: {e}")
                    noticias_texto.insert("1.0", "Erro ao carregar notícias.")

            except Exception as e:
                print("Falha ao atualizar dados de análise:", e)

        # 3) Chamamos pop-up depois de 500ms, garantindo que a tela apareça primeiro
        self.root.after(500, exibir_popup)

    def criar_barra_termometro(self, parent, sentiment_score=0, max_quadrados=20):
        """
        Cria a barra colorida indicando sentimento:
        - 'sentiment_score' de -100 (total negativo) a +100 (total positivo).
        """
        red_count = max_quadrados // 3
        yellow_count = max_quadrados // 3
        green_count = max_quadrados - red_count - yellow_count

        fraction = (sentiment_score + 100) / 200
        filled = int(fraction * max_quadrados)

        cores = []
        for i in range(max_quadrados):
            if i < filled:
                if i < red_count:
                    cor = "red"
                elif i < red_count + yellow_count:
                    cor = "yellow"
                else:
                    cor = "green"
            else:
                cor = "#d3d3d3"
            cores.append(cor)

        fig = Figure(figsize=(6, 0.5), dpi=100)
        ax = fig.add_subplot(111)
        ax.bar(range(len(cores)), [1] * len(cores), color=cores, edgecolor='black', width=1.0)
        ax.axis('off')

        canvas = FigureCanvasTkAgg(fig, master=parent)
        canvas.draw()
        canvas.get_tk_widget().pack(pady=20)

        # Indicações
        tk.Label(parent, text="Negativo", fg="red", font=("Arial", 10)).place(x=20, y=70)
        tk.Label(parent, text="Neutro", fg="orange", font=("Arial", 10)).place(x=270, y=70)
        tk.Label(parent, text="Positivo", fg="green", font=("Arial", 10)).place(x=500, y=70)

        tk.Label(parent, text=f"Sentimento Geral: {sentiment_score:.2f}%", font=("Arial", 12, "bold")).pack(pady=10)

    def mostrar_previsao(self):
        """
        Exibe análise de previsão, centralizada, com caixinhas e
        Valor Atual + Sentimentos Líquidos.
        """
        if self.current_frame:
            self.current_frame.destroy()

        self.current_frame = tk.Frame(self.root, bg="white")
        self.current_frame.pack(fill=tk.BOTH, expand=True)

        self.criar_barra_superior(self.current_frame, ativo="previsao")

        tk.Label(
            self.current_frame,
            text="Previsão experimental — treino com dados fictícios",
            font=("Arial", 16, "bold"),
            bg="white"
        ).pack(pady=10)

        # Obtém resultados da análise
        resultados = self.sentiment_analyzer.run_analysis()
        pos = resultados.get("Positivo", {})
        neg = resultados.get("Negativo", {})
        cryptos = set(pos.keys()).union(neg.keys())

        # Treina PricePredictor (fictício)
        predictor = PricePredictor()
        hist_sent = [5, -3, 8, 12, -10, 0, 3, -5, 15, -8]
        hist_var = [2, -1, 3, 4, -3, 0, 1, -2, 5, -4]
        predictor.treinar(hist_sent, hist_var)

        frame_previsoes = tk.Frame(self.current_frame, bg="white")
        frame_previsoes.pack(pady=10, anchor="center")

        tk.Label(
            frame_previsoes,
            text="Previsões:",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack()

        net_sent_dict = {}

        # Se no analyzer vier "btc", converter -> "bitcoin"
        ticker_map = {
            "btc": "bitcoin",
            "eth": "ethereum",
            "sol": "solana",
            "xrp": "ripple"
        }

        for crypto in cryptos:
            net_sentiment = pos.get(crypto, 0) - neg.get(crypto, 0)

            coin_id = crypto.lower()
            if coin_id in ticker_map:
                coin_id = ticker_map[coin_id]

            preco_atual = APIManager.obter_preco(coin_id) or 0.0

            try:
                predicted_variation = predictor.prever_variacao(net_sentiment)
            except:
                predicted_variation = 0

            if predicted_variation > 0:
                trend = "Alta"
            elif predicted_variation < 0:
                trend = "Queda"
            else:
                trend = "Estável"

            # Cria caixinha
            box_line = tk.Frame(
                frame_previsoes,
                bg="white",
                highlightthickness=1,
                highlightbackground="gray",
                bd=1
            )
            box_line.pack(pady=5, fill="x")

            label_text = (f"{crypto.upper()}: Previsão = {trend} "
                          f"({predicted_variation:.2f}%)  "
                          f"Valor Atual: ${preco_atual:,.2f}")

            tk.Label(
                box_line,
                text=label_text,
                font=("Arial", 12),
                bg="white"
            ).pack(padx=10, pady=5, anchor="center")

            net_sent_dict[crypto] = net_sentiment

        # Mostra sentimentos líquidos
        frame_sent = tk.Frame(self.current_frame, bg="white")
        frame_sent.pack(pady=20, anchor="center")

        tk.Label(
            frame_sent,
            text="Sentimentos Líquidos:",
            font=("Arial", 14, "bold"),
            bg="white"
        ).pack()

        for c, s in net_sent_dict.items():
            box_line = tk.Frame(
                frame_sent,
                bg="white",
                highlightthickness=1,
                highlightbackground="gray",
                bd=1
            )
            box_line.pack(pady=5, fill="x")
            label_text = f"{c.upper()}: Sentimento líquido = {s}"
            tk.Label(
                box_line,
                text=label_text,
                font=("Arial", 12),
                bg="white"
            ).pack(padx=10, pady=5, anchor="center")


if __name__ == "__main__":
    app = Interface()
    app.root.mainloop()
























