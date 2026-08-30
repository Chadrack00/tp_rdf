# video_detection.py 
import time 
import cv2 
import utils 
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
  
        cv2.imshow("Détection en temps réel - Appuyez sur q pour quitter", frame) 
        if cv2.waitKey(1) & 0xFF == ord('q'): 
            break 
  
    capture.release() 
    cv2.destroyAllWindows() 
  
if __name__ == "__main__": 
    lancer_detection_webcam() 
