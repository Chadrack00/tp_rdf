# utils.py 
import cv2 
import config 
  
def pretraiter(image): 
    """Applique la chaîne de prétraitement complète à une image BGR. 
  
    Paramètres 
    ---------- 
    image : np.ndarray 
        Image source au format BGR (telle que lue par cv2.imread). 
  
    Retourne 
    ------- 
    np.ndarray 
        Carte de contours binaire (sortie de Canny), prête pour findContours. 
    """ 
    gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) 
    flou = cv2.GaussianBlur(gris, config.TAILLE_NOYAU_GAUSSIEN, 0) 
    contours_canny = cv2.Canny(flou, config.SEUIL_CANNY_BAS, config.SEUIL_CANNY_HAUT) 
    # Dilatation légère pour refermer d'éventuelles discontinuités du contour 
    noyau = cv2.getStructuringElement(cv2.MORPH_RECT, (3, 3)) 
    return cv2.dilate(contours_canny, noyau, iterations=1) 
  
  
def calculer_centroide(contour): 
    """Calcule le centroïde (cx, cy) d'un contour via ses moments spatiaux.""" 
    m = cv2.moments(contour) 
    if m["m00"] == 0: 
        return 0, 0 
    return int(m["m10"] / m["m00"]), int(m["m01"] / m["m00"]) 
  
  
def dessiner_forme(image, forme): 
    """Dessine le contour, le centroïde et l'étiquette d'une FormeDetectee."""
    cv2.drawContours(image, [forme.contour], -1, config.COULEUR_CONTOUR, config.EPAISSEUR_TRAIT) 
    cv2.circle(image, (forme.cx, forme.cy), 4, config.COULEUR_CENTROIDE, -1) 
    etiquette = f"{forme.nom} ({forme.aire:.0f} px²)" 
    cv2.putText(image, etiquette, (forme.cx - 40, forme.cy - 10), 
                config.POLICE, 0.5, config.COULEUR_TEXTE, 1, cv2.LINE_AA) 
    return image 