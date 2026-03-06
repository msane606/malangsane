import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Portfolio Malang Sané", layout="wide")

# =========================
# TITRE ET PRESENTATION
# =========================
st.markdown("<h1 style='text-align: center; color: darkblue;'>MALANG SANÉ</h1>", unsafe_allow_html=True)
st.markdown("<h3 style='text-align: center; color: gray;'>Étudiant Géographie / Géomatique</h3>", unsafe_allow_html=True)

st.write("""
Étudiant en Master 2 Géographie et en BTS 2ᵉ année Géomatique, passionné par l’analyse spatiale, 
les SIG et l’aménagement du territoire. Sérieux, organisé et motivé, je souhaite mettre mes compétences 
au service d’un stage, d’un projet de recherche ou d’un emploi junior dans le domaine de la géomatique.
""")

st.write("---")

# =========================
# INFORMATIONS PERSONNELLES
# =========================
st.header("📌 Informations personnelles")
st.markdown("""
- **Né le :** 16 février 1998 à Bona  
- **Nationalité :** Sénégalaise  
- **Téléphone :** +221 77 300 01 30  
- **Email :** msane606@gmail.com  
- **Adresse :** Yeumbeul, Dakar  
- **LinkedIn :** [Malang Sané](https://www.linkedin.com/in/malang-san%C3%A9-78a0b5259/)  
""")

st.write("---")

# =========================
# COMPÉTENCES
# =========================
st.header("💼 Compétences")

# Colonnes pour séparer compétences techniques et personnelles
comp_cols = st.columns(2)

with comp_cols[0]:
    st.subheader("💻 Techniques")
    st.markdown("""
    - SIG et télédétection : **QGIS, ArcGIS, Erdas**  
    - Cartographie, analyse spatiale, géoréférencement, bases de données  
    - Word, Excel, PowerPoint, navigation Internet  
    - Gestion de projet et aménagement du territoire
    """)

with comp_cols[1]:
    st.subheader("🌟 Personnelles")
    st.markdown("""
    - Esprit d’équipe, autonomie, rigueur  
    - Bonne capacité d’analyse et d’adaptation  
    - Dynamique, courtois et motivé
    """)

st.write("---")

# =========================
# FORMATIONS
# =========================
st.header("🎓 Formations et certificats")
formations = [
    ("Master 2 Géographie (en cours)", "Université Cheikh Anta Diop", "2025/2026"),
    ("BTS Géomatique – 2ᵉ année (en cours)", "CEDT G15, Dakar", "2025/2026"),
    ("Licence en Géographie", "Université Cheikh Anta Diop", "2022/2023"),
    ("Certificat en entrepreneuriat et informatique", "DUNIA KATO / CENID / IAM", "2021"),
    ("Baccalauréat série L2", "Lycée de Bona", "2018/2019")
]

for titre, etablissement, annee in formations:
    st.markdown(f"**{titre}** – {etablissement} ({annee})")

st.write("---")

# =========================
# EXPÉRIENCES PROFESSIONNELLES
# =========================
st.header("💼 Expériences professionnelles")
experiences = [
    ("Stagiaire au Procasef", "Dakar", "14 juillet - 03 oct 2025"),
    ("Enquêtes statistiques avec ANSD", "Dakar", "2025/2026"),
    ("Analyse spatiale dans le cadre de projets universitaires", "Université Cheikh Anta Diop", "2022/2023"),
    ("Études de terrain en géographie", "DUNIA KATO / CENID / IAM", "2021")
]

for poste, lieu, periode in experiences:
    st.markdown(f"**{poste}** – {lieu} ({periode})")

st.write("---")

# =========================
# LANGUES
# =========================
st.header("🗣️ Langues")
st.markdown("""
- Français : courant  
- Anglais : niveau intermédiaire  
- Espagnol : lu et écrit  
- Wolof : excellent niveau
""")

st.write("---")

# =========================
# PROJETS & LOGICIELS
# =========================
st.header("🛠️ Projets & Logiciels")

proj_cols = st.columns(3)
projects = [
    ("Analyse spatiale avec SIG", "🔍", "green"),
    ("Cartographie thématique", "🗺️", "blue"),
    ("Études de terrain", "🌿", "orange")
]

for col, (name, icon, color) in zip(proj_cols, projects):
    with col:
        st.markdown(f"<div style='background-color:{color}; padding:10px; border-radius:10px; color:white; text-align:center;'>{icon} {name}</div>", unsafe_allow_html=True)

# Logiciels
soft_cols = st.columns(6)
software_list = ["QGIS", "ArcGIS", "ERDAS Imagine", "Word", "Excel", "PowerPoint"]
colors = ["#1f77b4", "#ff7f0e", "#2ca02c", "#d62728", "#9467bd", "#8c564b"]

for col, soft, color in zip(soft_cols, software_list, colors):
    with col:
        st.markdown(f"<div style='background-color:{color}; padding:8px; border-radius:8px; color:white; text-align:center;'>{soft}</div>", unsafe_allow_html=True)

st.write("---")

# =========================
# CENTRES D’INTERET
# =========================
st.header("🎨 Centres d’intérêt")
interests = [
    ("Géomatique", "📊", "#1f77b4"),
    ("Sport", "⚽", "#ff7f0e"),
    ("Musique", "🎵", "#2ca02c"),
    ("Lecture & documentaires", "📚", "#d62728")
]

int_cols = st.columns(len(interests))
for col, (name, icon, color) in zip(int_cols, interests):
    with col:
        st.markdown(f"<div style='background-color:{color}; padding:10px; border-radius:10px; color:white; text-align:center;'>{icon} {name}</div>", unsafe_allow_html=True)

st.write("---")

# =========================
# CONTACT
# =========================
st.header("📩 Contact")
with st.form("contact_form"):
    col1, col2 = st.columns(2)
    with col1:
        nom = st.text_input("Nom")
    with col2:
        email_input = st.text_input("Email")
    message = st.text_area("Message")
    submit = st.form_submit_button("Envoyer le message")
    if submit:
        if nom and email_input and message:
            st.success("Message envoyé !")
        else:
            st.error("Veuillez remplir tous les champs.")

# =========================
# FOOTER
# =========================
st.markdown(
    f"<br><center style='color: gray;'>© {datetime.now().year} MALANG SANÉ | Géomaticien</center>",
    unsafe_allow_html=True
)