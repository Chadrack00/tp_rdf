# shape_detecteur.py 
import math 
import cv2 
from dataclasses import dataclass 
import config 
import utils 
  
  
@dataclass 
class FormeDetectee: 
    nom: str 
    contour: object 
    nb_sommets: int 
    aire: float 
    perimetre: float 
    cx: int 
    cy: int 
  
  
class DetecteurFormes: 
    """Détecte et classifie les formes géométriques présentes dans une image.""" 
  
    def __init__(self, aire_min=config.AIRE_MIN, 
                 facteur_epsilon=config.FACTEUR_EPSILON): 
        self.aire_min = aire_min 
        self.facteur_epsilon = facteur_epsilon 
  
    def detecter(self, image): 
        """Pipeline complet : renvoie la liste des FormeDetectee trouvées.""" 
        carte_contours = utils.pretraiter(image) 
        contours, _ = cv2.findContours( 
            carte_contours, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE) 
  
        formes = [] 
        for contour in contours: 
            aire = cv2.contourArea(contour) 
            if aire < self.aire_min: 
                continue 
            polygone = self._approximer(contour) 
            nom = self._classifier(polygone, contour, aire) 
            perimetre = cv2.arcLength(contour, True) 
            cx, cy = utils.calculer_centroide(contour) 
            formes.append(FormeDetectee(nom, contour, len(polygone), 
                                                    aire, perimetre, cx, cy)) 
        return formes 
            
    def _approximer(self, contour): 
        """Approxime un contour par un polygone (Douglas-Peucker).""" 
        perimetre = cv2.arcLength(contour, True) 
        epsilon = self.facteur_epsilon * perimetre 
        return cv2.approxPolyDP(contour, epsilon, True) 
            
    def _classifier(self, polygone, contour, aire): 
        """Applique les règles de classification décrites en section 2.5.""" 
        n = len(polygone) 
        perimetre = cv2.arcLength(contour, True) 
        circularite = (4 * math.pi * aire / (perimetre ** 2) 
                    if perimetre > 0 else 0) 

        if n == 3: 
            return "Triangle" 
        elif n == 4: 
            x, y, w, h = cv2.boundingRect(polygone) 
            rapport = w / float(h) 
            borne = config.TOLERANCE_CARRE 
            return "Carré" if (1 - borne) <= rapport <= (1 + borne) else "Rectangle" 
        elif n == 5: 
            return "Pentagone" 
        elif n == 6: 
            return "Hexagone" 
        elif n > 6 and circularite > config.SEUIL_CIRCULARITE: 
            return "Cercle" 
        else: 
            return f"Polygone à {n} côtés"