import streamlit as st
from converter.engine import convert_to_webp

st.set_page_config(
    page_title="WebP Converter",
    page_icon="assets/logo.webp",
    layout="wide",
)

st.title("🖼️ WebP Converter")
st.write(
    "Convertissez vos images **JPG**, **JPEG** et **PNG** au format **WebP** "
    "pour améliorer les performances de vos sites web."
)


st.sidebar.header("⚙️ Paramètres")

quality = st.sidebar.slider(
    "Qualité",
    min_value=10,
    max_value=100,
    value=75,
)

max_width = st.sidebar.slider(
    "Largeur maximale (px)",
    min_value=400,
    max_value=3000,
    value=800,
)

method = st.sidebar.slider(
    "Niveau de compression",
    min_value=0,
    max_value=6,
    value=6,
)

uploaded_files = st.file_uploader(
    "Déposez une ou plusieurs images",
    type=["jpg", "jpeg", "png"],
    accept_multiple_files=True,
)

if uploaded_files:

    for uploaded_file in uploaded_files:

        webp_file, stats = convert_to_webp(
            uploaded_file,
            quality=quality,
            max_width=max_width,
            method=method,
        )

        col1, col2 = st.columns([1, 2])

        with col1:
            st.image(
                uploaded_file,
                caption=uploaded_file.name,
                use_container_width=True,
            )

        with col2:
            st.write(f"**Taille originale :** {stats['before'] / 1024:.2f} Ko")
            st.write(f"**Taille WebP :** {stats['after'] / 1024:.2f} Ko")
            st.write(f"**Gain :** {stats['gain']:.1f}%")

            st.download_button(
                label="⬇️ Télécharger le WebP",
                data=webp_file,
                file_name=f"{uploaded_file.name.rsplit('.', 1)[0]}.webp",
                mime="image/webp",
                use_container_width=True,
            )
