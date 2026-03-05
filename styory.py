from fpdf import FPDF
import os

# Estructura de datos validada con tus JPEGs
storybook_pages = [
    # 1. Poema Completo (Página completa)
    {
        "type": "single",
        "title": "Mariposa del aire",
        "text": "¡Qué hermosa eres!\nMariposa del aire,\ndorada y verde.\n\nLuz de candil,\nMariposa del aire,\n¡quédate ahí, ahí, ahí!",
        "image_path": "01_mariposa.jpeg"
    },
    # 2. Fábula Partes 1 y 2
    {
        "type": "split",
        "title_top": "El Juego",
        "text_top": "Un ratoncito curioso salió de su casa.\nSe puso a saltar en la barriga de un león grande\nque dormía una siesta muy tranquila.",
        "image_top": "03_leon_durmiendo.jpeg",
        "title_bottom": "El Susto",
        "text_bottom": "El león se despertó. Atrapó al ratón con su pata gigante\ny le dijo que no lo molestara.\nEl ratoncito pidió perdón con voz suave, y el león lo dejó ir.",
        "image_bottom": "04_leon_despierto.jpeg"
    },
    # 3. Fábula Partes 3 y 4
    {
        "type": "split",
        "title_top": "El Problema",
        "text_top": "Tiempo después, el león quedó atrapado\nen una red de cuerdas. No podía salir y pidió ayuda.",
        "image_top": "05_leon_red.jpeg",
        "title_bottom": "El Rescate",
        "text_bottom": "El ratoncito escuchó a su amigo y corrió a ayudarlo.\nUsó sus dientes pequeños para romper la red,\npoco a poco, hasta que el león quedó libre.",
        "image_bottom": "06_raton_red.jpeg"
    },
    # 4. Fábula Parte 5 (Página completa)
    {
        "type": "single",
        "title": "El Aprendizaje",
        "text": "Ningún acto de bondad se queda sin recompensa.\nHasta el amigo más pequeño puede ser de gran ayuda.",
        "image_path": "07_amigos.jpeg"
    }
]

class StorybookBookletPDF(FPDF):
    def add_cover(self):
        self.add_page()
        
        # 1. Portada: Estilo "Zumbido en el Jardín"
        img_mariposa = "01_mariposa.jpeg"
        
        # Insertar imagen sin distorsión, ajustada al ancho.
        if os.path.exists(img_mariposa):
            # w=216 hace que ocupe el ancho total. La altura se auto-calcula.
            self.image(img_mariposa, x=0, y=0, w=216)
        
        # 2. Banda Blanca Inferior (Limpia, sin parches)
        self.set_fill_color(248, 248, 248) # Blanco humo
        self.rect(0, 185, 216, 95, 'F') # Bloque sólido inferior
        
        # 3. Textos Centrados en la Banda Blanca
        self.set_y(195)
        self.set_text_color(40, 40, 40)
        
        self.set_font("helvetica", "B", 26)
        self.cell(0, 12, "Poema: Mariposa del aire", align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.set_font("helvetica", "I", 18)
        self.set_text_color(100, 100, 100)
        self.cell(0, 10, "(Federico García Lorca)", align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.ln(5)
        self.set_font("helvetica", "B", 22)
        self.set_text_color(40, 40, 40)
        self.cell(0, 12, "La fábula del león y el ratón", align="C", new_x="LMARGIN", new_y="NEXT")

        self.ln(10)
        self.set_font("helvetica", "B", 24)
        self.cell(0, 12, "Lara Real Robles", align="C")

    def draw_header(self):
        self.set_y(15)
        self.set_font("helvetica", "B", 14)
        self.set_text_color(180, 180, 180)
        self.cell(0, 10, "Lara Real Robles", align="R")

    def add_single_spread(self, page_data):
        # --- IZQUIERDA: Imagen Full ---
        self.add_page()
        if os.path.exists(page_data["image_path"]):
            # Cero distorsión: Forzamos altura (h=250), centramos calculando X según ratio 9:16
            img_h = 250
            img_w = img_h * (9/16)
            pos_x = (215.9 - img_w) / 2
            self.image(page_data["image_path"], x=pos_x, y=15, h=img_h)
        
        # --- DERECHA: Texto Full ---
        self.add_page()
        self.draw_header()
        
        # Centrado Vertical Matemático
        self.set_y(110) 
        self.set_font("helvetica", "B", 34)
        self.set_text_color(40, 40, 40)
        self.cell(0, 20, page_data["title"], align="C", new_x="LMARGIN", new_y="NEXT")
        
        self.ln(10)
        self.set_font("helvetica", size=26)
        self.multi_cell(0, 14, page_data["text"], align="C")

    def add_split_spread(self, page_data):
        # --- IZQUIERDA: 2 Imágenes (Arriba/Abajo) Cero Distorsión ---
        self.add_page()
        img_h = 125 # Mitad de página menos márgenes
        img_w = img_h * (9/16)
        pos_x = (215.9 - img_w) / 2 # Centrado horizontal
        
        if os.path.exists(page_data["image_top"]):
            self.image(page_data["image_top"], x=pos_x, y=10, h=img_h)
        if os.path.exists(page_data["image_bottom"]):
            self.image(page_data["image_bottom"], x=pos_x, y=145, h=img_h)

        # --- DERECHA: 2 Textos (Arriba/Abajo) Centrados Verticalmente ---
        self.add_page()
        self.draw_header()
        
        # Bloque Superior (Centro matemático de la mitad superior)
        self.set_y(50) 
        self.set_font("helvetica", "B", 28)
        self.set_text_color(40, 40, 40)
        self.cell(0, 15, page_data["title_top"], align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.set_font("helvetica", size=22)
        self.multi_cell(0, 12, page_data["text_top"], align="C")

        # Bloque Inferior (Centro matemático de la mitad inferior)
        self.set_y(185) 
        self.set_font("helvetica", "B", 28)
        self.set_text_color(40, 40, 40)
        self.cell(0, 15, page_data["title_bottom"], align="C", new_x="LMARGIN", new_y="NEXT")
        self.ln(5)
        self.set_font("helvetica", size=22)
        self.multi_cell(0, 12, page_data["text_bottom"], align="C")

def generar_pdf_booklet(pages, output_file="storybook_lara_perfecto.pdf"):
    print("Generando PDF estructurado (Sin Distorsión)...")
    pdf = StorybookBookletPDF(orientation="P", unit="mm", format="letter")
    pdf.set_auto_page_break(auto=False)
    
    pdf.add_cover() 
    
    for page in pages:
        if page["type"] == "single":
            pdf.add_single_spread(page)
        elif page["type"] == "split":
            pdf.add_split_spread(page)
            
    pdf.output(output_file)
    print(f"✔️ Archivo listo para impresión: {output_file}")

if __name__ == "__main__":
    # Asegúrate de que las imágenes estén en la misma carpeta que el script
    generar_pdf_booklet(storybook_pages)