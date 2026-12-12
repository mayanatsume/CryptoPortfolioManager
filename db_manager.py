import os
from config import DEMO
import mysql.connector

# A demonstração guarda apenas dados fictícios em memória.
_demo = [dict(id=1, nome='bitcoin', quantidade=0.15, preco_compra=51000.0), dict(id=2, nome='ethereum', quantidade=2.0, preco_compra=2800.0), dict(id=3, nome='solana', quantidade=12.0, preco_compra=105.0)]
_next = 4

def conectar():
    return mysql.connector.connect(host=os.getenv('DB_HOST','localhost'), port=int(os.getenv('DB_PORT','3306')), user=os.getenv('DB_USER','root'), password=os.getenv('DB_PASSWORD',''), database=os.getenv('DB_NAME','portfolio_cripto'))

def salvar_moeda(nome, quantidade, preco_compra):
    global _next
    if DEMO:
        _demo.append(dict(id=_next, nome=nome, quantidade=quantidade, preco_compra=preco_compra)); _next += 1
        return
    conn = conectar()
    try:
        cursor = conn.cursor(); cursor.execute('INSERT INTO portfolio (nome, quantidade, preco_compra) VALUES (%s, %s, %s)', (nome, quantidade, preco_compra)); conn.commit()
    finally: conn.close()

def carregar_moedas():
    if DEMO: return [dict(row) for row in _demo]
    conn = conectar()
    try:
        cursor = conn.cursor(dictionary=True); cursor.execute('SELECT id, nome, quantidade, preco_compra FROM portfolio'); return cursor.fetchall()
    finally: conn.close()

def excluir_moeda(id_moeda):
    if DEMO:
        _demo[:] = [row for row in _demo if row['id'] != int(id_moeda)]; return
    conn = conectar()
    try:
        cursor = conn.cursor(); cursor.execute('DELETE FROM portfolio WHERE id = %s', (id_moeda,)); conn.commit()
    finally: conn.close()
