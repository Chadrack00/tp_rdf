# video_detection.py 
import time 
import cv2 
import utils 
import tkinter as tk
from shape_detecteur import DetecteurFormes 
  
def lancer_detection_webcam(index_camera=0): 
    capture = cv2.VideoCapture(index_camera) 
    detecteur = DetecteurFormes() 
    temps_precedent = time.time() 
  
    while True: 
        ok, frame = capture.read() 
        if not ok: 
            break 
  
        formes = detecteur.detecter(frame) 
        for forme in formes: 
            utils.dessiner_forme(frame, forme) 
        maintenant = time.time() 
        fps = 1.0 / (maintenant - temps_precedent + 1e-6) 
        temps_precedent = maintenant 
        cv2.putText(frame, f"FPS: {fps:.1f}", (10, 25), 
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 255), 2) 
        nom_fenetre = "Détection en temps réel - Appuyez sur q pour quitter" 
 
        root = tk.Tk() 
        largeur_ecran = root.winfo_screenwidth() 
        hauteur_ecran = root.winfo_screenheight() 
        root.destroy() 
 
        frame = cv2.resize( 
            frame, 
            (largeur_ecran, hauteur_ecran), 
            interpolation=cv2.INTER_LINEAR 
        )
        cv2.imshow(nom_fenetre, frame) 
        cv2.resizeWindow( 
                    nom_fenetre, 
                    largeur_ecran, 
                    hauteur_ecran 
                ) 
        if cv2.waitKey(1) & 0xFF == ord('q'): 
            break 
  
    capture.release() 
    cv2.destroyAllWindows() 
  
if __name__ == "__main__": 
    lancer_detection_webcam() 
