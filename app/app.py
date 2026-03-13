import streamlit as st
import pandas as pd
import numpy as np
from PIL import Image
from datetime import datetime
from pathlib import Path

# -----------------------------
# CONFIGURAÇÃO DA PÁGINA
# -----------------------------
st.set_page_config(
    page_title="AgroSmart",
    page_icon="🌿",
    layout="wide"
)

# -----------------------------
# CAMINHOS
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent.parent
EXPORT_DIR = BASE_DIR / "exportacoes"
EXPORT_DIR.mkdir(exist_ok=True)
CSV_PATH = EXPORT_DIR / "resultados.csv"

# -----------------------------
# ESTILO
# -----------------------------
st.markdown("""
<style>
    .stApp {
        background: linear-gradient(180deg, #020617 0%, #0f172a 100%);
    }

    .block-container {
    padding-top: 1rem;
    padding-bottom: 2rem;
    max-width: 1150px;
    }   

    h1, h2, h3 {
        color: #f8fafc;
    }

    .hero-card {
        background: linear-gradient(135deg, #0f172a, #1e293b);
        padding: 28px;
        border-radius: 22px;
        border: 1px solid rgba(255,255,255,0.08);
        box-shadow: 0 10px 30px rgba(0,0,0,0.25);
        margin-bottom: 24px;
    }

    .section-card {
        background: linear-gradient(135deg, #0b1220, #172033);
        padding: 22px;
        border-radius: 20px;
        border: 1px solid rgba(255,255,255,0.06);
        box-shadow: 0 8px 24px rgba(0,0,0,0.18);
        margin-top: 0px;
    }

    .resultado-box {
        padding: 18px;
        border-radius: 14px;
        font-size: 22px;
        font-weight: 700;
        text-align: center;
        margin-top: 18px;
        margin-bottom: 16px;
        color: white;
    }

    .saudavel {
        background: linear-gradient(135deg, #166534, #22c55e);
    }

    .doente {
        background: linear-gradient(135deg, #991b1b, #ef4444);
    }

    .mini-info {
        background: rgba(255,255,255,0.04);
        padding: 16px;
        border-radius: 14px;
        border: 1px solid rgba(255,255,255,0.06);
        line-height: 1.8;
        color: #e2e8f0;
    }

    .footer-card {
        background: linear-gradient(135deg, #0f172a, #1e293b);
        padding: 22px;
        border-radius: 18px;
        border: 1px solid rgba(255,255,255,0.06);
        margin-top: 24px;
        color: #e2e8f0;
    }

    .stButton > button {
        width: 100%;
        background: linear-gradient(135deg, #22c55e, #15803d);
        color: white;
        border: none;
        border-radius: 12px;
        padding: 0.8rem 1.2rem;
        font-size: 16px;
        font-weight: 700;
    }

    .stButton > button:hover {
        color: white;
        border: none;
    }

    div:empty {
    display: none;
    }
</style>
""", unsafe_allow_html=True)

# -----------------------------
# FUNÇÃO DE CLASSIFICAÇÃO
# -----------------------------
def classificar_folha(image: Image.Image):
    img = image.convert("RGB")
    img = img.resize((256, 256))
    arr = np.array(img)

    r = arr[:, :, 0].astype(np.float32)
    g = arr[:, :, 1].astype(np.float32)
    b = arr[:, :, 2].astype(np.float32)

    # Máscara de pixels predominantemente verdes
    green_mask = (g > r + 10) & (g > b + 10) & (g > 60)

    # Máscara de pixels escuros/amarronzados
    brown_dark_mask = ((r > g) & (r > 60) & (g > 30) & (b < 120)) | ((r < 70) & (g < 70) & (b < 70))

    total_pixels = arr.shape[0] * arr.shape[1]
    green_ratio = np.sum(green_mask) / total_pixels
    brown_dark_ratio = np.sum(brown_dark_mask) / total_pixels

    # Regra simples de decisão
    if green_ratio >= 0.35 and brown_dark_ratio < 0.25:
        categoria = "Saudável"
        acuracia = min(0.99, round(0.75 + green_ratio * 0.5, 2))
    else:
        categoria = "Doente"
        acuracia = min(0.99, round(0.70 + brown_dark_ratio * 0.7, 2))

    return categoria, acuracia, round(green_ratio, 3), round(brown_dark_ratio, 3)

# -----------------------------
# CABEÇALHO
# -----------------------------
st.markdown("""
<div class="hero-card">
    <h1>🌿 AgroSmart</h1>
    <p style="font-size:18px; color:#e2e8f0;">
        Protótipo de visão computacional para classificar folhas como
        <b>Saudável</b> ou <b>Doente</b>.
    </p>
    <p style="color:#e2e8f0;">
        O sistema realiza uma análise visual simples da imagem, observando predominância
        de tons verdes e possíveis indícios de regiões escuras ou amarronzadas.
    </p>
</div>
""", unsafe_allow_html=True)

col_upload, col_resultado = st.columns([1.35, 1], gap="large")

uploaded_file = None

# -----------------------------
# COLUNA ESQUERDA
# -----------------------------
with col_upload:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Upload da imagem")

    uploaded_file = st.file_uploader(
        "Envie uma imagem de folha",
        type=["jpg", "jpeg", "png"]
    )

    image = None
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption="Imagem enviada", width="stretch")
    else:
        st.info("Faça o upload de uma imagem para iniciar a análise.")
    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# COLUNA DIREITA
# -----------------------------
with col_resultado:
    st.markdown('<div class="section-card">', unsafe_allow_html=True)
    st.subheader("Classificação")

    if uploaded_file is not None and image is not None:
        if st.button("Classificar imagem"):
            resultado, acuracia, green_ratio, brown_dark_ratio = classificar_folha(image)
            data_hora = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            classe_css = "saudavel" if resultado == "Saudável" else "doente"

            st.markdown(
                f'<div class="resultado-box {classe_css}">Resultado: {resultado}</div>',
                unsafe_allow_html=True
            )

            st.markdown(
                f"""
                <div class="mini-info">
                    <b>Acurácia estimada:</b> {acuracia}<br>
                    <b>Arquivo:</b> {uploaded_file.name}<br>
                    <b>Proporção de verde:</b> {green_ratio}<br>
                    <b>Regiões escuras/amarronzadas:</b> {brown_dark_ratio}<br>
                    <b>Data/Hora:</b> {data_hora}
                </div>
                """,
                unsafe_allow_html=True
            )

            dados = {
                "nome_imagem": uploaded_file.name,
                "categoria_detectada": resultado,
                "acuracia": acuracia,
                "proporcao_verde": green_ratio,
                "regioes_escuras_ou_amarronzadas": brown_dark_ratio,
                "data_hora": data_hora
            }

            df_novo = pd.DataFrame([dados])

            if CSV_PATH.exists():
                df_existente = pd.read_csv(CSV_PATH)
                df_final = pd.concat([df_existente, df_novo], ignore_index=True)
            else:
                df_final = df_novo

            df_final.to_csv(CSV_PATH, index=False)

            st.success("Resultado salvo com sucesso em exportacoes/resultados.csv")

            csv_bytes = df_final.to_csv(index=False).encode("utf-8")
            st.download_button(
                label="Baixar histórico CSV",
                data=csv_bytes,
                file_name="resultados.csv",
                mime="text/csv"
            )

            with st.expander("Visualizar histórico de classificações"):
                st.dataframe(df_final, width="stretch")
    else:
        st.warning("Envie uma imagem para habilitar a classificação.")

    st.markdown('</div>', unsafe_allow_html=True)

# -----------------------------
# RODAPÉ
# -----------------------------
st.markdown("""
<div class="footer-card">
    <h3>Aplicabilidade no Agronegócio</h3>
    <p>
        A proposta do AgroSmart é apoiar a identificação inicial da saúde das plantas
        por meio da análise de imagens, ajudando no monitoramento das lavouras,
        redução de perdas e tomada de decisão mais rápida no campo.
    </p>
</div>
""", unsafe_allow_html=True)