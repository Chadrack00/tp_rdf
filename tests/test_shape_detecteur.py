import cv2 
import numpy as np 
from shape_detecteur import DetecteurFormes 
  
def _image_avec_forme(fonction_dessin): 
    image = np.full((200, 200, 3), 255, dtype=np.uint8) 
    fonction_dessin(image) 
    return image 
  
def test_detection_carre_synthetique(): 
    image = _image_avec_forme( 
        lambda im: cv2.rectangle(im, (50, 50), (150, 150), (0, 0, 0), -1)) 
    formes = DetecteurFormes().detecter(image) 
    assert len(formes) == 1 
    assert formes[0].nom == "Carré" 
  
def test_detection_rectangle_synthetique(): 
    image = _image_avec_forme( 
        lambda im: cv2.rectangle(im, (30, 60), (170, 140), (0, 0, 0), -1)) 
    formes = DetecteurFormes().detecter(image) 
    assert formes[0].nom == "Rectangle" 
  
def test_detection_cercle_synthetique(): 
    image = _image_avec_forme( 
        lambda im: cv2.circle(im, (100, 100), 60, (0, 0, 0), -1)) 
    formes = DetecteurFormes().detecter(image) 
    assert formes[0].nom == "Cercle" 
  
def test_aucune_forme_sur_image_vide(): 
    image = np.full((200, 200, 3), 255, dtype=np.uint8) 
    formes = DetecteurFormes().detecter(image) 
    assert len(formes) == 0

def test_contour_bruite_reste_classifie(): 
    rng = np.random.default_rng(42) 
    image = _image_avec_forme( 
        lambda im: cv2.rectangle(im, (50, 50), (150, 150), (0, 0, 0), -1)) 
    bruit = rng.normal(0, 12, image.shape).astype(np.int16) 
    image = np.clip(image.astype(np.int16) + bruit, 0, 255).astype(np.uint8) 
    formes = DetecteurFormes().detecter(image) 
    assert len(formes) >= 1 
    assert formes[0].nom == "Carré" 