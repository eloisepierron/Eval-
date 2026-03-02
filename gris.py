import cv2
import numpy as np

image = cv2.imread('/Users/eloisepierron/Documents/semestre 6/IA/planes/plane1.jpg') #Loading image

gris = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY) # Convertir en niveau de gris
gris_clair = cv2.convertScaleAbs(gris, alpha=1.5, beta=30) # 1️⃣ Gris plus clair
gris_sombre = cv2.convertScaleAbs(gris, alpha=0.7, beta=-30) # 2️⃣ Gris plus sombre
gris_contraste = cv2.equalizeHist(gris) # 3️⃣ Gris avec contraste augmenté

# Affichage des images
cv2.imshow("Image originale", image)
cv2.imshow("Gris normal", gris)
cv2.imshow("Gris clair", gris_clair)
cv2.imshow("Gris sombre", gris_sombre)
cv2.imshow("Gris contraste", gris_contraste)

cv2.waitKey(0)
cv2.destroyAllWindows()