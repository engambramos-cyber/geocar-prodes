
import streamlit as st

st.set_page_config(
    page_title="GeoCAR - Monitoramento Ambiental",
    page_icon="🌱",
    layout="wide"
)

st.title("🌱 GeoCAR")
st.subheader("Monitoramento e Inteligência Ambiental")

st.markdown("---")

st.header("Consulta de imóveis rurais")

st.write(
    "Sistema de consulta de sobreposições "
    "ambientais SICAR e PRODES/INPE."
)

sicar = st.text_input(
    "Informe o código SICAR ou CARMS",
    placeholder="Digite o código do imóvel rural"
)

st.subheader("Critérios de análise")

col1, col2, col3 = st.columns(3)

col1.metric("Área mínima", "6,25 ha")
col2.metric("Data inicial", "22/07/2008")
col3.metric("Biomas", "Todos")

st.info(
    "Período: 22/07/2008 até a última "
    "base disponível do INPE."
)

st.write("• Recorte pelo limite da propriedade")
st.write("• Área calculada após o recorte")
st.write("• Sem aplicação de buffer")
st.write("• Identificação dos alertas por UUID")

if st.button(
    "Realizar análise ambiental",
    type="primary"
):
    if not sicar.strip():
        st.warning("Informe o código do imóvel.")
    else:
        st.write("Imóvel informado:", sicar)
        st.warning(
            "A integração com as bases oficiais "
            "ainda está em desenvolvimento. "
            "Nenhuma análise foi realizada."
        )

st.markdown("---")

st.subheader("Arquivos previstos")

a, b, c = st.columns(3)

a.button("Laudo PDF", disabled=True)
b.button("Shapefile ZIP", disabled=True)
c.button("Planilha Excel", disabled=True)

st.caption(
    "GeoCAR | Fontes previstas: "
    "SICAR e PRODES/INPE"
)
