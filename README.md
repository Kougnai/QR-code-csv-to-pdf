📦 Générateur de QR Codes pour Traçabilité (AppSheet)
📋 Contexte
Cette application a été développée pour répondre à une problématique concrète de gestion de stock dans un établissement de restauration.

Pour assurer une traçabilité rigoureuse, l'établissement utilise une solution AppSheet. Ce générateur de QR codes permet de créer rapidement les étiquettes physiques indispensables au scan et au suivi des produits dans l'inventaire.

🚀 Fonctionnalités
Importation en masse : Traitement de fichiers CSV contenant des centaines de références (testé pour 400+).

Génération de PDF : Création automatique d'une planche A4 prête à imprimer.

Mise en page optimisée : Disposition en 3 colonnes avec bordures de découpe intégrées.

Étiquetage clair : Chaque QR code est accompagné du nom du produit pour éviter toute erreur manuelle.

🛠️ Installation & Utilisation
Préparer le fichier : Créez un CSV avec une colonne nommée Produits.

Lancer l'app : Importez le fichier sur l'interface Streamlit.

Imprimer : Téléchargez le PDF et imprimez-le en "Taille réelle" (échelle 100%).

💻 Technologies utilisées
Python 3

Streamlit (Interface utilisateur)

qrcode & Pillow (Génération d'images)

fpdf2 (Création du document PDF)
