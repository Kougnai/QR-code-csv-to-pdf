import streamlit as st
import pandas as pd
import qrcode
from fpdf import FPDF
import io

st.set_page_config(page_title="Générateur QR - Optimisé", layout="centered")

st.title("📦 Générateur d'étiquettes QR")

uploaded_file = st.file_uploader("Importer le CSV (colonne 'Produits')", type="csv")

if uploaded_file:
    df = pd.read_csv(uploaded_file)
    
    if 'Produits' not in df.columns:
        st.error("La colonne 'Produits' est absente du fichier.")
    else:
        st.success(f"{len(df)} produits détectés.")
        
        if st.button("Générer le PDF optimisé (40/page)"):
            pdf = FPDF()
            pdf.set_auto_page_break(auto=False) # Gestion manuelle pour précision
            pdf.add_page()
            
            # --- Configuration 5 colonnes / 8 lignes ---
            cols = 5
            rows_per_page = 8
            
            w_page = 210
            h_page = 297
            margin = 10
            
            # Calcul dynamique des dimensions
            col_width = (w_page - (2 * margin)) / cols
            row_height = (h_page - (2 * margin)) / rows_per_page
            
            curr_col = 0
            curr_row = 0

            for index, row in df.iterrows():
                nom = str(row['Produits'])
                
                # --- PROTECTION UNICODE POUR FPDF ---
                # Remplace l'apostrophe typographique ’ par une standard '
                nom_pdf = nom.replace("’", "'")
                # Encode et décode en latin-1 pour remplacer les caractères impossibles par des équivalents proches ou des "?"
                nom_pdf = nom_pdf.encode('latin-1', 'replace').decode('latin-1')
                # ------------------------------------

                # Coordonnées actuelles
                x = margin + (curr_col * col_width)
                y = margin + (curr_row * row_height)

                # Génération QR (compacte) - Utilise toujours le texte d'origine exact pour le QR code
                qr = qrcode.QRCode(box_size=10, border=1)
                qr.add_data(nom)
                qr.make(fit=True)
                img_qr = qr.make_image(fill_color="black", back_color="white")
                
                img_buf = io.BytesIO()
                img_qr.save(img_buf, format="PNG")
                img_buf.seek(0)

                # Dessin de l'étiquette
                pdf.set_draw_color(220, 220, 220) 
                pdf.rect(x, y, col_width, row_height)

                # Insertion QR (réduit à 25mm pour laisser la place au texte)
                qr_size = 25
                pdf.image(img_buf, x=x + (col_width - qr_size)/2, y=y + 2, w=qr_size)
                
                # Texte du produit sécurisé en bas de l'étiquette
                pdf.set_xy(x + 1, y + qr_size + 4)
                pdf.set_font("Helvetica", size=7)
                pdf.multi_cell(col_width - 2, 3, nom_pdf, align='C')
                
                # Logique de grille
                curr_col += 1
                if curr_col >= cols:
                    curr_col = 0
                    curr_row += 1
                
                # Nouvelle page
                if curr_row >= rows_per_page and index < len(df) - 1:
                    pdf.add_page()
                    curr_row = 0
                    curr_col = 0

            pdf_output = pdf.output()
            st.download_button(
                "📥 Télécharger le PDF optimisé",
                data=bytes(pdf_output),
                file_name="etiquettes_stockage_A4.pdf",
                mime="application/pdf"
            )
