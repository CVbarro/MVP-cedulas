# Detector de Cédulas Falsas

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-API-009688?logo=fastapi&logoColor=white)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.7.2-F7931E?logo=scikitlearn&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-Compose-2496ED?logo=docker&logoColor=white)
![Tests](https://img.shields.io/badge/tests-PyTest-0A9EDC?logo=pytest&logoColor=white)

Aplicação full stack que classifica uma cédula como **autêntica** ou **falsa** a partir de quatro medidas numéricas extraídas de sua imagem. O modelo de machine learning é treinado em um notebook, exportado como arquivo e servido de forma embarcada por uma API.

**Vídeo de apresentação:** https://www.loom.com/share/860a514a16bf4f3e8a6fc454617f6447

> MVP desenvolvido para a pós-graduação, integrando as disciplinas Engenharia de Sistemas de Software Inteligentes, Desenvolvimento Full Stack Básico e Desenvolvimento de Software Seguro.

## Sumário

1. [Contexto e motivação](#contexto-e-motivação)
2. [Dados](#dados)
3. [Modelagem](#modelagem)
4. [Arquitetura](#arquitetura)
5. [Como executar](#como-executar)
6. [Testes automatizados](#testes-automatizados)
7. [Segurança e privacidade](#segurança-e-privacidade)
8. [Limitações](#limitações)
9. [Créditos](#créditos)

## Contexto e motivação

Cédulas falsas causam prejuízo a comerciantes e consumidores, e a verificação visual nem sempre é confiável. Um classificador treinado com exemplos rotulados pode apoiar essa triagem.

O tema foi escolhido por:

- **Formulação clara:** problema de classificação binária (autêntica ou falsa).
- **Dados compactos e limpos:** quatro atributos numéricos e nenhum valor ausente.
- **Ausência de dados pessoais**, o que simplifica a análise de privacidade.
- **Ineditismo:** o dataset não foi utilizado nas aulas da disciplina.

## Dados

- **Fonte:** *Banknote Authentication*, UCI Machine Learning Repository (CC BY 4.0).
- **Volume:** 1.372 registros (24 duplicados removidos antes da separação treino/teste).
- **Classes:** 0 = autêntica e 1 = falsa. A fonte não nomeia as classes; esta é uma suposição adotada no projeto.

Cada imagem de cédula foi resumida em quatro atributos estatísticos:

| Atributo | Descrição |
|---|---|
| `variancia` | Dispersão dos tons da imagem |
| `assimetria` | Concentração dos tons de um lado da distribuição |
| `curtose` | Presença de valores extremos (muito claros ou muito escuros) |
| `entropia` | Grau de irregularidade da textura |

## Modelagem

O processo completo está documentado em [`notebook/mvp_cedulas.ipynb`](notebook/mvp_cedulas.ipynb) e pode ser executado do início ao fim no Google Colab.

1. **Carga** dos dados por URL.
2. **Holdout** estratificado: 80% treino e 20% teste (270 amostras).
3. **Pipelines** que combinam transformação de dados (sem escala, normalização ou padronização) e modelo, evitando vazamento de dados na validação.
4. **Algoritmos comparados:** KNN, Árvore de Classificação, Naive Bayes e SVM.
5. **Otimização de hiperparâmetros** com `GridSearchCV` e validação cruzada estratificada de 10 folds (métrica: F1).
6. **Avaliação** no conjunto de teste e **exportação** do pipeline vencedor (`modelo.joblib`).

### Resultados

| Modelo | F1 (validação cruzada) | Acurácia (teste) |
|---|---|---|
| **SVM (RBF, MinMax)** | **1,000** | **1,000** |
| KNN | 0,999 | 1,000 |
| Árvore de Classificação | 0,986 | 1,000 |
| Naive Bayes | 0,817 | 0,844 |

**Ponto de atenção:** o desempenho perfeito em 270 amostras indica classes muito separáveis, mas não garante generalização. Os dados provêm de um único processo de captura, e outra câmera ou outras cédulas exigiriam nova validação.

## Arquitetura

```
┌──────────────┐   JSON    ┌─────────────────────────┐        ┌────────────────┐
│  Front-end   │ ────────► │  API (FastAPI)          │ ─────► │ modelo.joblib  │
│  HTML/CSS/JS │ ◄──────── │  valida e chama predict │ ◄───── │ (pipeline)     │
└──────────────┘ resultado └─────────────────────────┘        └────────────────┘
```

```
notebook/              treinamento do modelo (Google Colab)
api/
├── main.py            aplicação FastAPI e CORS
├── routers/           endpoints
├── services/          carga do modelo e predição
├── schemas/           validação das entradas (Pydantic)
├── model/             modelo.joblib
└── tests/             teste de desempenho e dados de teste
app/                   interface web
docker-compose.yml     orquestração dos serviços
```

**Endpoint:** `POST /predicoes/`

```json
// Requisição
{ "variancia": -6.3364, "assimetria": 9.2848, "curtose": 0.014275, "entropia": -6.7844 }

// Resposta
{ "classe": 1, "resultado": "Falsa" }
```

A documentação interativa fica em `http://localhost:8000/docs`.

## Como executar

### Com Docker (recomendado)

Pré-requisito: Docker Desktop em execução.

```bash
docker compose up --build
```

Acesse **http://localhost:5500**. Para encerrar: `Ctrl+C` e `docker compose down`.

### Sem Docker

Pré-requisito: [uv](https://docs.astral.sh/uv/). Em dois terminais:

```bash
# API
cd api
uv run uvicorn main:app

# Front-end
cd app
uv run python -m http.server 5500
```

### Notebook

Abra `notebook/mvp_cedulas.ipynb` no Google Colab e use **Ambiente de execução > Executar tudo**.

## Testes automatizados

O teste em `api/tests/test_modelo.py` carrega o modelo e o avalia em dados de teste fixos, falhando caso as métricas fiquem abaixo dos limites:

| Métrica | Mínimo | Justificativa |
|---|---|---|
| Acurácia | 0,98 | Qualidade geral |
| Recall | 0,99 | Deixar passar uma nota falsa é o erro mais grave |
| F1 | 0,98 | Equilíbrio entre precisão e recall |

```bash
# Local
cd api && uv run pytest

# Docker
docker compose run --rm api pytest
```

### Substituição do modelo

1. Treine o novo modelo no notebook e substitua `api/model/modelo.joblib`.
2. Execute os testes. Se falharem, o modelo **não deve ser implantado**.
3. Mantenha `api/tests/teste.csv` fora do treinamento do novo modelo.

## Segurança e privacidade

- **Dados:** o dataset não contém dados pessoais. Se o sistema passasse a registrar quem apresentou a nota (nome, CPF, local), seriam necessárias minimização, pseudonimização e controle de acesso, em conformidade com a LGPD.
- **Validação de entrada:** a API rejeita valores fora de faixas plausíveis.
- **CORS:** restrito à origem do front-end.
- **Integridade do modelo:** arquivos `.joblib` podem executar código na carga; usar apenas modelos de origem confiável.
- **Para produção:** autenticação, HTTPS e limitação de requisições.

## Limitações

- Conjunto de dados pequeno e de fonte única.
- O usuário informa as quatro medidas já calculadas; a aplicação não processa a imagem da cédula.
- Projeto acadêmico, não destinado a decisões reais de autenticação de dinheiro.

## Créditos

Lohweg, V. *Banknote Authentication*. UCI Machine Learning Repository. CC BY 4.0.
https://archive.ics.uci.edu/dataset/267/banknote+authentication