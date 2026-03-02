Tk().withdraw()  # Cache la fenêtre principale tkinter
image_path = filedialog.askopenfilename(
    title="Sélectionner une image",
    filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp *.gif"), ("Tous les fichiers", "*.*")]
)

if not image_path:
    print("Aucune image sélectionnée.")
    exit()
