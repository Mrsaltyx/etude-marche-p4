import json
import base64
import os
import pandas as pd
import matplotlib.pyplot as plt
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN

os.makedirs('slides_assets', exist_ok=True)

# ------------------------------------------------------------------
# 1. Extraire les graphiques Matplotlib des notebooks exécutés
# ------------------------------------------------------------------
with open('01_exploration_preparation_ultime.ipynb', encoding='utf-8') as f:
    nb1 = json.load(f)
with open('02_acp_clustering_ultime.ipynb', encoding='utf-8') as f:
    nb2 = json.load(f)

def extract_images(nb, cell_idx, prefix):
    """Extrait les images PNG des outputs d'une cellule."""
    cell = nb['cells'][cell_idx]
    paths = []
    for i, out in enumerate(cell.get('outputs', [])):
        data = out.get('data', {})
        if 'image/png' in data:
            img_bytes = base64.b64decode(data['image/png'])
            path = f'slides_assets/{prefix}_{i}.png'
            with open(path, 'wb') as fimg:
                fimg.write(img_bytes)
            paths.append(path)
    return paths

assets = []

# Notebook 1 : EDA
imgs = extract_images(nb1, 21, 'n1_boxplots')
if len(imgs) >= 2:
    assets.append(('Boxplots - variables positives (échelle log)', imgs[0]))
    assets.append(('Boxplots - variables signées standardisées', imgs[1]))

imgs = extract_images(nb1, 23, 'n1_histogrammes')
if imgs:
    assets.append(('Histogrammes des variables clés PESTEL', imgs[0]))

imgs = extract_images(nb1, 25, 'n1_heatmap')
if imgs:
    assets.append(('Matrice de corrélations', imgs[0]))

# Notebook 2 : ACP / Clustering
imgs = extract_images(nb2, 12, 'n2_eboulis')
if imgs:
    assets.append(("Éboulis des valeurs propres", imgs[0]))

imgs = extract_images(nb2, 14, 'n2_cercles')
if imgs:
    assets.append(("Cercle des corrélations F1 x F2", imgs[0]))

imgs = extract_images(nb2, 17, 'n2_plan_factoriel')
if imgs:
    assets.append(("Plan factoriel des individus", imgs[0]))

imgs = extract_images(nb2, 19, 'n2_dendrogramme')
if imgs:
    assets.append(("Dendrogramme CAH (orientation horizontale)", imgs[0]))

imgs = extract_images(nb2, 21, 'n2_coude_silhouette')
if imgs:
    assets.append(("Choix du nombre de clusters", imgs[0]))

imgs = extract_images(nb2, 25, 'n2_clusters')
if imgs:
    assets.append(("Clusters K-Means sur le plan factoriel", imgs[0]))

imgs = extract_images(nb2, 27, 'n2_heatmap_clusters')
if imgs:
    assets.append(("Profils standardisés des clusters", imgs[0]))

# ------------------------------------------------------------------
# 2. Générer le Top 15 en version Matplotlib
# ------------------------------------------------------------------
carte = pd.read_csv('carte_ultime.csv', sep=';', encoding='utf-8-sig')
top15 = carte.head(15).copy()

fig, ax = plt.subplots(figsize=(10, 7))
colors = plt.cm.RdYlGn(top15['Score_global'] / top15['Score_global'].max())
ax.barh(top15['Zone'][::-1], top15['Score_global'][::-1], color=colors[::-1], edgecolor='white')
ax.set_xlabel('Score global d\'attractivité', fontsize=12)
ax.set_title('Top 15 des pays cibles (approche PESTEL élargie)', fontsize=14, fontweight='bold')
ax.grid(axis='x', alpha=0.3)
for i, (zone, score) in enumerate(zip(top15['Zone'][::-1], top15['Score_global'][::-1])):
    ax.text(score + 0.01, i, f'{score:.3f}', va='center', fontsize=9)
plt.tight_layout()
top15_path = 'slides_assets/top15.png'
plt.savefig(top15_path, dpi=150, bbox_inches='tight')
plt.close()
assets.append(('Top 15 des pays cibles', top15_path))

# ------------------------------------------------------------------
# 3. Créer le PowerPoint
# ------------------------------------------------------------------
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

# Couleurs d'entreprise (modifiable)
TITLE_COLOR = '1F4E78'  # bleu foncé

def add_title_slide(title, subtitle):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # blank
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(2.5), Inches(12.333), Inches(1.5))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(44)
    p.font.bold = True
    p.alignment = PP_ALIGN.CENTER

    sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(4.2), Inches(12.333), Inches(1))
    tf = sub_box.text_frame
    p = tf.paragraphs[0]
    p.text = subtitle
    p.font.size = Pt(24)
    p.alignment = PP_ALIGN.CENTER
    return slide

def add_text_slide(title, bullets):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.333), Inches(0.9))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(32)
    p.font.bold = True

    body_box = slide.shapes.add_textbox(Inches(0.7), Inches(1.3), Inches(12), Inches(5.8))
    tf = body_box.text_frame
    tf.word_wrap = True
    for i, bullet in enumerate(bullets):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()
        p.text = f'• {bullet}'
        p.font.size = Pt(22)
        p.space_after = Pt(12)
    return slide

def add_image_slide(title, img_path):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(12.333), Inches(0.8))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    p.text = title
    p.font.size = Pt(28)
    p.font.bold = True

    slide.shapes.add_picture(img_path, Inches(0.85), Inches(1.1), width=Inches(11.633))
    return slide

# Slides de structure
add_title_slide(
    'La poule qui chante',
    'Expansion internationale à l\'exportation de volaille'
)

add_text_slide(
    'Contexte et objectif',
    [
        'Entreprise française fictive souhaitant se développer à l\'international.',
        'Marché mondial de la volaille : forte concurrence, enjeux sanitaires et logistiques.',
        'Objectif : identifier les pays les plus propices à l\'entrée d\'un exportateur.',
        'Approche : données FAO + Banque Mondiale, ACP et clustering.'
    ]
)

add_text_slide(
    'Données et filtrage métier',
    [
        'Sources : FAO (2017) et Banque Mondiale (PIB, stabilité, urbanisation, sous-nutrition).',
        'Appariement des pays via les codes ISO3.',
        'Filtres : population ≥ 1M habitants, imports ≥ 5 kt, hors France.',
        '96 pays retenus pour la modélisation.'
    ]
)

# Slides de graphiques
for title, img_path in assets:
    add_image_slide(title, img_path)

# Slide recommandations
add_text_slide(
    'Recommandations',
    [
        'Prioriser le Top 15 (score global > 0,40) avec des stratégies par région.',
        'Pays du Golfe : positionnement premium, circuits modernes.',
        'Marchés asiatiques : volumes, logistique portuaire.',
        'Vérifier les barrières non tarifaires (normes sanitaires, distribution locale).',
        'Ré-actualiser l\'analyse avec des données post-COVID et géopolitiques.'
    ]
)

# Slide limites
add_text_slide(
    'Limites et perspectives',
    [
        'Données 2017 : ne capture pas les chocs récents (Ukraine, COVID, inflation).',
        'Pondérations du score arbitraires, à scénariser selon la stratégie.',
        'Absence de données sur la concurrence locale et les barrières réglementaires.',
        'Perspectives : coûts de transport, Doing Business, analyse temporelle.'
    ]
)

prs.save('presentation_poule_qui_chante.pptx')
print(f"Presentation cree : presentation_poule_qui_chante.pptx ({len(assets)} graphiques + slides de texte)")
