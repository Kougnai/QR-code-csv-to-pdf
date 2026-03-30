import streamlit as st
import pandas as pd
import qrcode
from fpdf import FPDF
import io

st.set_page_config(page_title="Générateur QR - 3 Colonnes", layout="centered")

st.title("📦 Générateur d'étiquettes QR CODE")

uploaded_file = st.file_uploader("Importer le CSV (colonne 'Produits')", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    
    if 'Produits' not in df.columns:
        st.error("La colonne 'Produits' est absente du fichier.")
    else:
        st.success(f"{len(df)} produits prêts.")
        
        if st.button("Générer le PDF de découpe"):
            pdf = FPDF()
            pdf.set_auto_page_break(auto=True, margin=15)
            pdf.add_page()
            
            # Paramètres précis pour 3 colonnes sur A4
            col_width = 60   # Largeur étiquette
            row_height = 65  # Hauteur étiquette
            margin_x = 15    # Marge gauche
            margin_y = 20    # Marge haute
            
            curr_x, curr_y = margin_x, margin_y

            for index, row in df.iterrows():
                nom = str(row['Produits'])
                
                # Génération QR
                qr = qrcode.make(nom)
                img_buf = io.BytesIO()
                qr.save(img_buf, format="PNG")
                img_buf.seek(0)

                # Dessin du cadre de découpe (gris clair)
                pdf.set_draw_color(200, 200, 200) 
                pdf.rect(curr_x, curr_y, col_width, row_height)

                # Insertion QR (centré dans la colonne)
                pdf.image(img_buf, x=curr_x + 10, y=curr_y + 5, w=40)
                
                # Texte du produit
                pdf.set_xy(curr_x, curr_y + 48)
                pdf.set_font("Helvetica", size=9)
                # Multi_cell permet de gérer les noms longs sur 2 lignes
                pdf.multi_cell(col_width, 5, nom, align='C')
                
                # Logique de placement (3 par ligne)
                if (index + 1) % 3 == 0:
                    curr_x = margin_x
                    curr_y += row_height
                else:
                    curr_x += col_width

                # Saut de page si on dépasse le bas
                if curr_y + row_height > 270 and (index + 1) % 3 != 0:
                    pdf.add_page()
                    curr_y = margin_y
                    curr_x = margin_x
                elif curr_y + row_height > 270:
                    pdf.add_page()
                    curr_y = margin_y

            pdf_output = pdf.output()
            st.download_button(
                "📥 Télécharger le PDF (3 colonnes + guides)",
                data=bytes(pdf_output),
                file_name="planches_decoupe_3col.pdf",
                mime="application/pdf"
            )