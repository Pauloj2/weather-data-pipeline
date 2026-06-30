<h1 align="center">🌦️ Pipeline de Coleta de Dados Climáticos</h1>
<h3 align="center">Docker · Python · Open-Meteo API · Power BI</h3>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.12-3776AB?style=for-the-badge&logo=python&logoColor=white" alt="Python"/>
  <img src="https://img.shields.io/badge/Docker-29.x-2496ED?style=for-the-badge&logo=docker&logoColor=white" alt="Docker"/>
  <img src="https://img.shields.io/badge/Pandas-2.2-150458?style=for-the-badge&logo=pandas&logoColor=white" alt="Pandas"/>
  <img src="https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?style=for-the-badge&logo=powerbi&logoColor=black" alt="Power BI"/>
  <img src="https://img.shields.io/badge/Open--Meteo-API-1E90FF?style=for-the-badge" alt="Open-Meteo"/>
</p>

<p align="center">
  Pipeline de dados que coleta informações meteorológicas de <b>Patrocínio – MG</b>
  pela API pública <b>Open-Meteo</b>, executa tudo dentro de um <b>container Docker</b>,
  persiste os resultados em <b>CSV</b> via <b>volume compartilhado</b> e alimenta um
  <b>dashboard interativo no Power BI</b>.
</p>

---

## 📑 Índice

- [Demonstração](#-demonstração)
- [Visão Geral](#-visão-geral)
- [Arquitetura](#-arquitetura)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Dados Coletados](#-dados-coletados)
- [Tecnologias](#-tecnologias)
- [Como Executar](#-como-executar)
- [Dashboard no Power BI](#-dashboard-no-power-bi)
- [Persistência de Dados](#-persistência-de-dados)
- [API Utilizada](#-api-utilizada)
- [Entregáveis](#-entregáveis)
- [Autor](#-autor)

---

## 🎬 Demonstração

### 📊 Dashboard no Power BI

<p align="center">
  <img src="imagens/dashboard.png" alt="Dashboard Climático - Patrocínio MG" width="850"/>
</p>

### 💻 Execução no Docker

<p align="center">
  <img src="imagens/execucao-docker.png" alt="Execução do container Docker" width="850"/>
</p>

> 🎥 **Vídeo demonstrativo:** [assista no YouTube](https://youtu.be/SEU-VIDEO-AQUI)

---

## 🔎 Visão Geral

Este projeto demonstra a construção de um **pipeline de dados moderno**, integrando
coleta automatizada de informações, execução em ambiente conteinerizado,
persistência de dados e visualização analítica.

A aplicação consulta dados meteorológicos em uma API pública, processa as
informações e gera automaticamente um arquivo **CSV** — tudo dentro de um
**container Docker**, garantindo isolamento e reprodutibilidade do ambiente. Os
dados são persistidos em uma pasta compartilhada entre o container e o host por
meio de um **volume Docker**, e depois consumidos pelo **Power BI**.

---

## 🏗️ Arquitetura

```
Internet (API Open-Meteo)
        ↓
   Container Docker
        ↓
    Script Python
        ↓
 Processamento dos dados
        ↓
     Arquivo CSV
        ↓
    Volume Docker
        ↓
Sistema Operacional (Host)
        ↓
      Power BI
        ↓
  Dashboard Analítico
```

**Fluxo de funcionamento:**

1. O container Docker é iniciado via Docker Compose.
2. O script Python é executado automaticamente.
3. É feita uma requisição à API Open-Meteo.
4. A resposta JSON é processada.
5. Os dados relevantes são organizados em tabela.
6. A tabela é exportada para CSV.
7. O arquivo é salvo na pasta compartilhada (volume).
8. O Power BI acessa o arquivo no host.
9. O dashboard é atualizado com as informações mais recentes.

---

## 🗂️ Estrutura do Projeto

```
api-clima-docker/
├── app/
│   ├── coleta.py          # Script de coleta e processamento
│   ├── requirements.txt   # Dependências Python
│   └── Dockerfile         # Imagem Docker da aplicação
├── dados/
│   └── clima.csv          # Gerado automaticamente (volume)
├── imagens/               # Prints usados no README
├── docker-compose.yml     # Orquestração do container
├── .gitignore
└── README.md
```

---

## 🛰️ Dados Coletados

| Campo           | Descrição                          | Unidade |
|-----------------|------------------------------------|---------|
| `data_hora`     | Data e hora da consulta (UTC-3)    | —       |
| `cidade`        | Cidade consultada                  | —       |
| `temperatura_c` | Temperatura atual                  | °C      |
| `umidade_pct`   | Umidade relativa do ar             | %       |
| `vento_kmh`     | Velocidade do vento                | km/h    |
| `pressao_hpa`   | Pressão atmosférica (superfície)   | hPa     |

> 💡 A cada execução um novo registro é **acrescentado** ao `dados/clima.csv`,
> formando um histórico ideal para análise temporal no Power BI.

---

## 🔧 Tecnologias

| Categoria        | Ferramentas                              |
|------------------|------------------------------------------|
| Linguagem        | Python 3.12                              |
| Bibliotecas      | Requests · Pandas                        |
| Conteinerização  | Docker · Docker Compose                  |
| Visualização     | Microsoft Power BI Desktop               |
| Controle de versão | Git · GitHub                           |

---

## ▶️ Como Executar

### Pré-requisitos

- [Docker Desktop](https://www.docker.com/products/docker-desktop/) instalado e em execução.

### Passo a passo

```bash
# 1. Clone o repositório
git clone https://github.com/<seu-usuario>/api-clima-docker.git
cd api-clima-docker

# 2. Construa a imagem e execute o container
docker compose up --build
```

A aplicação irá automaticamente:

- ✅ construir a imagem Docker;
- ✅ instalar as dependências;
- ✅ consultar a API Open-Meteo;
- ✅ processar os dados;
- ✅ gerar/atualizar `dados/clima.csv`;
- ✅ encerrar a execução.

### Nova coleta

```bash
docker compose up
```

### Encerrar e limpar

```bash
docker compose down
```

---

## 📊 Dashboard no Power BI

1. Abra o **Power BI Desktop**.
2. **Obter Dados → Texto/CSV** e selecione `dados/clima.csv`.
3. Confirme a codificação **65001: Unicode (UTF-8)** e clique em **Carregar**.
4. Defina a coluna `data_hora` como tipo **Data/Hora** (para ordenação cronológica correta).
5. Construa os elementos:
   - 🟦 **Cartões de destaque**: temperatura, umidade, vento e pressão atuais;
   - 📈 **Gráfico de linha**: comparação entre temperatura, umidade e velocidade do vento;
   - 📋 **Tabela**: data/hora, temperatura, umidade, vento e pressão.
6. Para atualizar após uma nova coleta: **Página Inicial → Atualizar**.

---

## 💾 Persistência de Dados

O `docker-compose.yml` mapeia a pasta local `./dados` para `/dados` dentro do container:

```yaml
volumes:
  - ./dados:/dados
```

Assim, mesmo após o encerramento do container, o `clima.csv` permanece disponível no host.

---

## 🌐 API Utilizada

**[Open-Meteo](https://open-meteo.com/)** — gratuita, sem necessidade de chave de
acesso, com dados em tempo real no formato JSON.

```
https://api.open-meteo.com/v1/forecast
  ?latitude=-18.9441
  &longitude=-46.9925
  &current=temperature_2m,relative_humidity_2m,wind_speed_10m,surface_pressure
  &timezone=America/Sao_Paulo
```

---

## 📦 Entregáveis

- [x] Código-fonte da aplicação (`app/coleta.py`)
- [x] Dockerfile
- [x] docker-compose.yml
- [x] requirements.txt
- [x] Pasta de saída com o CSV (`dados/`)
- [x] Dashboard desenvolvido no Power BI
- [x] README.md com instruções
- [ ] Repositório GitHub público
- [ ] Vídeo demonstrativo (YouTube não listado)

---

## 👤 Autor

Desenvolvido por **Paulo Junior Rodrigues** para fins educacionais.

<p align="center">
  ⭐ Se este projeto te ajudou, deixe uma estrela no repositório!
</p>
