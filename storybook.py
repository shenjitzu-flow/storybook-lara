from fpdf import FPDF
import os

# 1. Datos Estructurados (Separados para respirar)
storybook_pages = [
    {
        "title": "Mariposa del aire",
        "text": "¡Qué hermosa eres!\nMariposa del aire,\ndorada y verde.\n\nLuz de candil,\nMariposa del aire,\n¡quédate ahí, ahí, ahí!",
        "image_path": "01_mariposa.jpg"
    },
    {
        "title": "El Juego",
        "text": "Un ratoncito curioso salió de su casa.\nSe puso a saltar en la barriga de un león grande\nque dormía una siesta muy tranquila.",
        "image_path": "03_leon_durmiendo.jpg"
    },
    {
        "title": "El Susto",
        "text": "El león se despertó. Atrapó al ratón con su pata gigante\ny le dijo que no lo molestara.\nEl ratoncito pidió perdón con voz suave, y el león lo dejó ir.",
        "image_path": "04_leon_despierto.jpg"
    },
    {
        "title": "El Problema",
        "text": "Tiempo después, el león quedó atrapado\nen una red de cuerdas. No podía salir y pidió ayuda.",
        "image_path": "05_leon_red.jpg"
    },
    {
        "title": "El Rescate",
        "text": "El ratoncito escuchó a su amigo y corrió a ayudarlo.\nUsó sus dientes pequeños para romper la red,\npoco a poco, hasta que el león quedó libre.",
        "image_path": "06_raton_red.jpg"
    },
    {
        "title": "El Aprendizaje",
        "text": "Ningún acto de bondad se queda sin recompensa.\nHasta el amigo más pequeño puede ser de gran ayuda.",
        "image_path": "07_amigos.jpg"
    }
]

class ZumbidoPDF(FPDF):
    def add_cover(self):
        self.add_page()
        # Fondo Off-White editorial
        self.set_fill_color(250, 250, 250)
        self.rect(0, 0, 215.9, 279.4, 'F')
        
        img_mariposa = "01_mariposa.jpg"
        if os.path.exists(img_mariposa):
            # Imagen centrada, sin tocar bordes (Estilo Zumbido)
            img_h = 160
            img_w = img_h * (9/16)
            pos_x = (215.9 - img_w) / 2
            self.image(img_mariposa, x=pos_x, y=20, w=img_w, h=img_h)
        
        # Textos de Portada
        self.set_y(200)
        self.set_text_color(40, 40, 40)
        self.set_font("helvetica", "B", 24)
        self.cell(0, 10, "El Zumbido en el Jardín", align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("helvetica", "I", 16)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, "(Poema y Fábula)", align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.ln(10)
        self.set_font("helvetica", "", 18)
        self.set_text_color(40, 40, 40)
        self.cell(0, 10, "De Lara Real Robles", align="C")

    def draw_header(self):
        self.set_y(15)
        self.set_font("helvetica", "", 12)
        self.set_text_color(160, 160, 160)
        self.cell(0, 10, "LARA REAL ROBLES", align="R")

    def add_editorial_spread(self, page_data):
        # --- PÁGINA IZQUIERDA: Imagen 9:16 Centrada ---
        self.add_page()
        self.set_fill_color(250, 250, 250)
        self.rect(0, 0, 215.9, 279.4, 'F')
        
        if os.path.exists(page_data["image_path"]):
            # Forzamos la altura a 220mm, el ancho se calcula solo (aprox 123mm)
            img_h = 220
            img_w = img_h * (9/16)
            pos_x = (215.9 - img_w) / 2
            pos_y = (279.4 - img_h) / 2
            self.image(page_data["image_path"], x=pos_x, y=pos_y, w=img_w, h=img_h)

        # --- PÁGINA DERECHA: Texto Elegante ---
        self.add_page()
        self.draw_header()
        
        # Centrado Vertical Matemático
        self.set_y(110) 
        self.set_font("helvetica", "B", 26)
        self.set_text_color(30, 30, 30)
        self.cell(0, 15, page_data["title"], align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.ln(5)
        self.set_font("helvetica", "", 20)
        self.set_text_color(60, 60, 60)
        self.multi_cell(0, 12, page_data["text"], align="C")

def generar_pdf(pages, output_file="storybook_lara_editorial.pdf"):
    print("Generando PDF estilo editorial...")
    pdf = ZumbidoPDF(orientation="P", unit="mm", format="letter")
    pdf.set_auto_page_break(auto=False)
    
    pdf.add_cover() 
    
    # Agrega una página en blanco detrás de la portada para que las imágenes caigan en pares
    pdf.add_page() 
    
    for page in pages:
        pdf.add_editorial_spread(page)
            
    pdf.output(output_file)
    print(f"✔️ Archivo listo para imprimir como Folleto: {output_file}")

if __name__ == "__main__":
    generar_pdf(storybook_pages)