Projeto Acadêmico - Simone Silva
Sobre o Projeto: Gerenciador de Portfólio de Criptomoedas
Este projeto é um Gerenciador de Portfólio de Criptomoedas que permite acompanhar preços de criptomoedas, calcular lucros ou prejuízos, analisar sentimentos através de notícias e comentários em redes sociais, prever tendências futuras com aprendizado de máquina e gerenciar um portfólio personalizado. Ele utiliza Python e a biblioteca Tkinter para a interface gráfica.
<img width="1911" height="1144" alt="cryptoportf_img" src="https://github.com/user-attachments/assets/2dcbea12-649e-4119-83f9-b4c92363fcf1" />

🔥 Interface do Projeto
Tela principal do programa:
telaprincipal

Página de Análise de Sentimentos baseada em notícias e redes sociais:
analisesentimentos

Tabela mostrando o portfólio de criptomoedas adicionadas pelo usuário:
portfolio

Página de Análise de Previsão mostrando crescimento ou queda: prediction

Funcionalidades
Página Inicial:
Exibe os preços atuais de Bitcoin, Ethereum e USDT.
Mostra gráficos históricos (BTC e ETH) e um gráfico de lucro/prejuízo.
Adicionar Moedas:
Permite adicionar criptomoedas ao portfólio com quantidade e preço de compra.
Portfólio:
Exibe uma tabela com detalhes das moedas no portfólio.
Atualizações automáticas de preços a cada 5 minutos usando a API CoinGecko.
Análise de Sentimentos (Tempo de espera 2 segundos para atualizar a página):
Realiza análise de sentimentos baseada em:
Notícias obtidas via CryptoPanic.
Postagens populares do Reddit (subreddit r/cryptocurrency).
Mostra (leva 2 segundos para atualizar):
Um termômetro visual indicando o sentimento geral (negativo, neutro ou positivo).
Uma tabela de criptomoedas mais mencionadas com suas porcentagens de menções positivas e negativas.
Principais Notícias do Dia:
Exibe os títulos das principais notícias do dia obtidas diretamente do CryptoPanic.
Previsão de Preço:
Utiliza aprendizado de máquina (scikit-learn) para prever variações futuras dos preços.
Combina análise heurística e modelos de regressão linear para fornecer previsões mais confiáveis.
Banco de Dados
O projeto utiliza MySQL para armazenar os dados do portfólio.
Configuração do Banco de Dados
Instale o MySQL:

Faça o download e instale o MySQL Server a partir do site oficial.
Certifique-se de criar um usuário e senha para o MySQL.
Crie o Banco de Dados:

Execute os seguintes comandos no MySQL:
CREATE DATABASE portfolio_db;
USE portfolio_db;
CREATE TABLE moedas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    quantidade FLOAT NOT NULL,
    preco_compra FLOAT NOT NULL
);
Configurar Conexão no Projeto:

No código, configure os detalhes de conexão no arquivo responsável pela conexão com o banco (db_manager.py):
import mysql.connector
connection = mysql.connector.connect(
    host="localhost",
    user="SEU_USUARIO",         # Substitua pelo seu usuário MySQL
    password="SUA_SENHA",       # Substitua pela sua senha MySQL
    database="portfolio_db"     # Banco de dados criado
)
Requisitos
Certifique-se de ter os seguintes componentes instalados:

Python 3.8 ou superior
Banco de Dados MySQL
Bibliotecas Python (instale com pip install -r requirements.txt):
Se preferir, pode instalar manualmente:
requests
matplotlib
textblob
praw
mysql-connector-python
numpy
scikit-learn
python-dotenv
tweepy
Como Executar
Extraia os arquivos do .zip.
Instale as dependências: pip install -r requirements.txt
🌎 English Version
📌 Cryptocurrency Portfolio Manager
This project is a Cryptocurrency Portfolio Manager that allows users to track crypto prices, calculate profits/losses, analyze sentiment through news and social media, and predict future trends using machine learning. Built with Python and Tkinter.

🔥 Project Interface
Main Screen:
Main Screen

Sentiment Analysis based on news and social media:
Sentiment Analysis

Portfolio Overview:
Portfolio

Price Prediction page for trend forecasting:
Prediction

🔹 Features
✔️ Live Crypto Prices – Tracks Bitcoin, Ethereum, and USDT prices.
✔️ Portfolio Management – Add and update your cryptocurrency holdings.
✔️ Sentiment Analysis – Evaluates market sentiment from CryptoPanic and Reddit.
✔️ News Aggregation – Displays the latest cryptocurrency news.
✔️ Machine Learning Predictions – Uses scikit-learn for price trend forecasting.

🔹 Database & Setup
MySQL is used for storing portfolio data.
To set up the database, run:
CREATE DATABASE portfolio_db;
USE portfolio_db;
CREATE TABLE moedas (
    id INT AUTO_INCREMENT PRIMARY KEY,
    nome VARCHAR(50) NOT NULL,
    quantidade FLOAT NOT NULL,
    preco_compra FLOAT NOT NULL
);
## Modo com serviços externos
Copiar `.env.example` para `.env`, definir DEMO_MODE=0 e configurar credenciais novas e a base MySQL `portfolio_cripto`, com tabela `portfolio` (id, nome, quantidade, preco_compra). Os serviços externos e a integração real não foram testados nesta revisão. Não publicar `.env`, bases de dados nem executáveis antigos.

## Revisão de segurança
Esta cópia foi extraída apenas dos ficheiros Python do projeto original. Não inclui o histórico Git, o PDF académico, o website de terceiros nem o executável antigo. As credenciais anteriormente expostas devem ser revogadas/rodadas no serviço de origem; a sua remoção do código atual não elimina o histórico do repositório antigo. Criar um repositório novo, inicialmente privado, para esta cópia.
