# main.py 
import sys 
import cv2 
import utils 
import tkinter as tk
from shape_detecteur import DetecteurFormes 
  
def main(chemin_image, chemin_sortie=None):
    image = cv2.imread(chemin_image) 
    if image is None: 
        raise FileNotFoundError(f"Image introuvable : {chemin_image}") 
  
    detecteur = DetecteurFormes() 
    formes = detecteur.detecter(image) 
    print(f"{len(formes)} forme(s) détectée(s) :") 
  
    resultat = image.copy() 
    for forme in formes: 
        print(f"  - {forme.nom} | aire={forme.aire:.0f}px² " 
              f"| centroïde=({forme.cx},{forme.cy})") 
        utils.dessiner_forme(resultat, forme) 
  
    if chemin_sortie: 
        cv2.imwrite(chemin_sortie, resultat) 
    root = tk.Tk() 
    largeur_ecran = root.winfo_screenwidth() 
    hauteur_ecran = root.winfo_screenheight() 
    root.destroy() 
  
    nom_fenetre = "Détection de formes géométriques" 

    cv2.namedWindow(nom_fenetre, cv2.WINDOW_NORMAL) 
    cv2.resizeWindow( 
    nom_fenetre, 
    largeur_ecran, 
    hauteur_ecran 
    ) 
    cv2.imshow("Détection de formes géométriques", resultat) 
    cv2.waitKey(0) 
    cv2.destroyAllWindows() 
  
if __name__ == "__main__": 
    chemin = sys.argv[1] if len(sys.argv) > 1 else "data/images_test/formes1.png" 
    sortie = sys.argv[2] if len(sys.argv) > 2 else "data/resultats/formes1_annotee.png" 
    main(chemin, sortie)