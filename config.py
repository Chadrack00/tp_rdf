# config.py 
"""Paramètres globaux du système de détection de formes.""" 
  
# --- Prétraitement --- 
TAILLE_NOYAU_GAUSSIEN = (5, 5) 
SEUIL_CANNY_BAS  = 50 
SEUIL_CANNY_HAUT = 150 
  
# --- Extraction et filtrage des contours --- 
AIRE_MIN = 300          # aire minimale (px²) pour qu'un contour soit retenu 
  
# --- Approximation polygonale --- 
FACTEUR_EPSILON = 0.02  # proportion du périmètre du contour 
  
# --- Classification --- 
TOLERANCE_CARRE = 0.10       # marge autour du rapport d'aspect = 1.0 
SEUIL_CIRCULARITE = 0.80     # au-delà : forme classée comme cercle 
  
# --- Visualisation --- 
COULEUR_CONTOUR   = (0, 255, 0)     # vert (BGR) 
COULEUR_TEXTE     = (255, 255, 255) # blanc 
COULEUR_CENTROIDE = (0, 0, 255)     # rouge 
EPAISSEUR_TRAIT = 2 
POLICE = 0  # cv2.FONT_HERSHEY_SIMPLEX 