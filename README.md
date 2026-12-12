# Crypto Portfolio Manager
Projeto académico de Python com interface Tkinter, gráficos Matplotlib, gestão de carteira, análise de sentimento e regressão linear experimental.

## Demonstração local (Windows, PowerShell)

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe main.py
```

Por omissão, usa dados sintéticos e armazenamento em memória; alterações desaparecem ao fechar. Não necessita de chaves nem MySQL. Os preços e notícias não são reais. O modelo de regressão usa dados de treino fictícios e não constitui uma previsão validada.

## Modo com serviços externos
Copiar `.env.example` para `.env`, definir DEMO_MODE=0 e configurar credenciais novas e a base MySQL `portfolio_cripto`, com tabela `portfolio` (id, nome, quantidade, preco_compra). Os serviços externos e a integração real não foram testados nesta revisão. Não publicar `.env`, bases de dados nem executáveis antigos.

## Revisão de segurança
Esta cópia foi extraída apenas dos ficheiros Python do projeto original. Não inclui o histórico Git, o PDF académico, o website de terceiros nem o executável antigo. As credenciais anteriormente expostas devem ser revogadas/rodadas no serviço de origem; a sua remoção do código atual não elimina o histórico do repositório antigo. Criar um repositório novo, inicialmente privado, para esta cópia.
