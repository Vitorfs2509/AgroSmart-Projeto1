# 🌿 AgroSmart

Protótipo de **visão computacional aplicada ao agronegócio** para classificar folhas como **Saudáveis** ou **Doentes** a partir de imagens.

O sistema realiza uma análise visual simples baseada em cores da imagem, observando principalmente:

- predominância de tons verdes
- presença de regiões escuras ou amarronzadas

Esses indicadores são usados para inferir a saúde da folha.

---

# 🎯 Objetivo do Projeto

O AgroSmart foi desenvolvido como um protótipo para demonstrar como técnicas simples de **visão computacional** podem ser utilizadas para apoiar a análise da saúde de plantas no agronegócio.

A solução permite:

- análise automática de imagens de folhas
- classificação entre folhas saudáveis e doentes
- geração de dados estruturados para análise posterior

---

# ⚙️ Como o sistema funciona

O sistema segue as seguintes etapas:

### 1️⃣ Upload da imagem

O usuário envia uma imagem de folha através da interface.

A imagem é carregada utilizando a biblioteca **Pillow**.

---

### 2️⃣ Conversão da imagem em matriz de pixels

A imagem é convertida em um array numérico utilizando **NumPy**.

Cada pixel da imagem possui três valores:

| Canal | Significado |
|------|-------------|
R | Intensidade de vermelho |
G | Intensidade de verde |
B | Intensidade de azul |

Cada valor varia de **0 a 255**.

---

### 3️⃣ Identificação de pixels verdes

O sistema identifica pixels predominantemente verdes usando a regra:
O sistema identifica pixels predominantemente verdes usando a regra:


G > R
G > B
G acima de determinado nível mínimo


Isso permite estimar a quantidade de vegetação saudável presente na imagem.

Essa métrica gera a variável:


proporcao_verde


Exemplo:


0.46 = 46% da imagem possui tons verdes


---

### 4️⃣ Identificação de regiões escuras ou amarronzadas

O sistema também identifica pixels que podem indicar:

- manchas
- deterioração
- secagem da folha
- possíveis doenças

Isso gera a variável:


regioes_escuras_ou_amarronzadas


Exemplo:


0.50 = 50% da imagem possui regiões escuras ou marrons


---

### 5️⃣ Regra de classificação

A classificação é feita com base nas métricas calculadas.

Regra simplificada:


Se houver predominância de verde
e poucas regiões escuras
→ folha saudável


Caso contrário:


→ folha doente


---

### 6️⃣ Cálculo de confiança (acurácia estimada)

O sistema gera uma **estimativa de confiança** baseada nos indicadores detectados.

Essa métrica indica o quão consistente foi a classificação.

Exemplo:


Acurácia estimada: 0.92


Isso significa aproximadamente **92% de confiança na classificação**.

---

# 📊 Exportação de dados

Cada análise realizada pelo sistema é registrada em um arquivo CSV.

Arquivo:


exportacoes/resultados.csv


Estrutura do arquivo:

| Coluna | Descrição |
|------|-----------|
nome_imagem | nome do arquivo enviado |
categoria_detectada | saudável ou doente |
acuracia | confiança estimada |
proporcao_verde | quantidade de verde na imagem |
regioes_escuras_ou_amarronzadas | quantidade de manchas |
data_hora | momento da análise |

Esses dados permitem análises futuras e acompanhamento da saúde das plantas.

---

# 🖥️ Interface do sistema

A aplicação possui:

- upload de imagem
- visualização da folha
- classificação automática
- histórico das análises
- download do CSV com os resultados

A interface foi construída utilizando **Streamlit**.

---

# 📦 Tecnologias utilizadas

- Python
- Streamlit
- NumPy
- Pandas
- Pillow

---

# 📁 Estrutura do projeto


AgroSmart_Fase1/
│
├── app/
│ └── app.py
│
├── exportacoes/
│ └── resultados.csv
│
├── imagens_teste/
│
├── relatorio/
│
├── video/
│
├── requirements.txt
├── README.md
└── info_projeto.txt


---

# 🚀 Como executar o projeto

### 1️⃣ Criar ambiente virtual


python -m venv venv


### 2️⃣ Ativar ambiente

Windows:


venv\Scripts\activate


---

### 3️⃣ Instalar dependências


pip install -r requirements.txt


---

### 4️⃣ Executar o sistema


streamlit run app/app.py


A aplicação abrirá automaticamente no navegador.

---

# 🌱 Aplicação no agronegócio

A análise automática de folhas pode auxiliar produtores rurais em diversas atividades:

- identificação precoce de doenças
- monitoramento da saúde das lavouras
- redução de perdas na produção
- apoio à tomada de decisão agrícola

Embora este projeto seja um protótipo, ele demonstra o potencial da visão computacional no setor agrícola.

---

# 📚 Finalidade acadêmica

Este projeto foi desenvolvido como parte de uma atividade prática de **Visão Computacional**, com o objetivo de aplicar conceitos de:

- processamento de imagens
- análise de cores
- classificação baseada em características visuais
- exportação estruturada de dados

---