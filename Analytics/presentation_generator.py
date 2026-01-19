from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
import os
import sys

def create_presentation():
    # Get script directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    
    # Crea una nuova presentazione
    prs = Presentation()
    prs.slide_width = Inches(10)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Titolo
    slide1 = prs.slides.add_slide(prs.slide_layouts[6])  # Layout vuoto
    
    # Sfondo colorato
    background = slide1.shapes.add_shape(
        1,  # Rectangle
        0, 0,
        prs.slide_width,
        prs.slide_height
    )
    background.fill.solid()
    background.fill.fore_color.rgb = RGBColor(46, 134, 193)
    background.line.fill.background()
    
    # Titolo
    title_box = slide1.shapes.add_textbox(
        Inches(1), Inches(2.5),
        Inches(8), Inches(1.5)
    )
    title_frame = title_box.text_frame
    title_frame.text = "Sistema di Gestione Prenotazioni\nRistorante Elegante"
    
    for paragraph in title_frame.paragraphs:
        paragraph.alignment = PP_ALIGN.CENTER
        paragraph.font.size = Pt(44)
        paragraph.font.bold = True
        paragraph.font.color.rgb = RGBColor(255, 255, 255)
    
    # Sottotitolo
    subtitle_box = slide1.shapes.add_textbox(
        Inches(1), Inches(4.5),
        Inches(8), Inches(0.8)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = "Analisi Dati - Ultimi 3 Mesi"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.alignment = PP_ALIGN.CENTER
    subtitle_para.font.size = Pt(28)
    subtitle_para.font.color.rgb = RGBColor(255, 255, 255)
    
    # Slide 2: Occupazione Oraria
    slide2 = prs.slides.add_slide(prs.slide_layouts[5])  # Title only
    
    title2 = slide2.shapes.title
    title2.text = "Occupazione Media per Fascia Oraria"
    title2.text_frame.paragraphs[0].font.size = Pt(32)
    title2.text_frame.paragraphs[0].font.bold = True
    title2.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
    
    chart_path = os.path.join(script_dir, 'output', 'occupazione_oraria.png')
    if os.path.exists(chart_path):
        slide2.shapes.add_picture(
            chart_path,
            Inches(0.5), Inches(1.5),
            width=Inches(9)
        )
    else:
        print(f"⚠️  Chart not found: {chart_path}")
    
    # Aggiungi note
    notes_box = slide2.shapes.add_textbox(
        Inches(0.5), Inches(6.5),
        Inches(9), Inches(0.8)
    )
    notes_frame = notes_box.text_frame
    notes_frame.text = "📊 La fascia oraria 19:00-21:00 registra il maggior numero di prenotazioni"
    notes_frame.paragraphs[0].font.size = Pt(14)
    notes_frame.paragraphs[0].font.color.rgb = RGBColor(52, 73, 94)
    
    # Slide 3: Prenotazioni Settimanali
    slide3 = prs.slides.add_slide(prs.slide_layouts[5])
    
    title3 = slide3.shapes.title
    title3.text = "Distribuzione Settimanale delle Prenotazioni"
    title3.text_frame.paragraphs[0].font.size = Pt(32)
    title3.text_frame.paragraphs[0].font.bold = True
    title3.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
    
    chart_path = os.path.join(script_dir, 'output', 'prenotazioni_settimanali.png')
    if os.path.exists(chart_path):
        slide3.shapes.add_picture(
            chart_path,
            Inches(0.5), Inches(1.5),
            width=Inches(9)
        )
    else:
        print(f"⚠️  Chart not found: {chart_path}")
    
    notes_box3 = slide3.shapes.add_textbox(
        Inches(0.5), Inches(6.5),
        Inches(9), Inches(0.8)
    )
    notes_frame3 = notes_box3.text_frame
    notes_frame3.text = "📊 Weekend e Venerdì sono i giorni con maggiore affluenza"
    notes_frame3.paragraphs[0].font.size = Pt(14)
    notes_frame3.paragraphs[0].font.color.rgb = RGBColor(52, 73, 94)
    
    # Slide 4: Tendenze 3 Mesi
    slide4 = prs.slides.add_slide(prs.slide_layouts[5])
    
    title4 = slide4.shapes.title
    title4.text = "Tendenze Prenotazioni - Ultimi 3 Mesi"
    title4.text_frame.paragraphs[0].font.size = Pt(32)
    title4.text_frame.paragraphs[0].font.bold = True
    title4.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
    
    chart_path = os.path.join(script_dir, 'output', 'tendenze_3_mesi.png')
    if os.path.exists(chart_path):
        slide4.shapes.add_picture(
            chart_path,
            Inches(0.5), Inches(1.5),
            width=Inches(9)
        )
    else:
        print(f"⚠️  Chart not found: {chart_path}")
    
    notes_box4 = slide4.shapes.add_textbox(
        Inches(0.5), Inches(6.5),
        Inches(9), Inches(0.8)
    )
    notes_frame4 = notes_box4.text_frame
    notes_frame4.text = "📊 La media mobile mostra una tendenza costante con picchi nei weekend"
    notes_frame4.paragraphs[0].font.size = Pt(14)
    notes_frame4.paragraphs[0].font.color.rgb = RGBColor(52, 73, 94)
    
    # Slide 5: Distribuzione Ospiti
    slide5 = prs.slides.add_slide(prs.slide_layouts[5])
    
    title5 = slide5.shapes.title
    title5.text = "Distribuzione per Numero di Ospiti"
    title5.text_frame.paragraphs[0].font.size = Pt(32)
    title5.text_frame.paragraphs[0].font.bold = True
    title5.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
    
    chart_path = os.path.join(script_dir, 'output', 'distribuzione_ospiti.png')
    if os.path.exists(chart_path):
        slide5.shapes.add_picture(
            chart_path,
            Inches(0.5), Inches(1.5),
            width=Inches(9)
        )
    else:
        print(f"⚠️  Chart not found: {chart_path}")
    
    notes_box5 = slide5.shapes.add_textbox(
        Inches(0.5), Inches(6.5),
        Inches(9), Inches(0.8)
    )
    notes_frame5 = notes_box5.text_frame
    notes_frame5.text = "📊 Le prenotazioni per 2 e 4 persone sono le più comuni"
    notes_frame5.paragraphs[0].font.size = Pt(14)
    notes_frame5.paragraphs[0].font.color.rgb = RGBColor(52, 73, 94)
    
    # Slide 6: Conclusioni
    slide6 = prs.slides.add_slide(prs.slide_layouts[5])
    
    title6 = slide6.shapes.title
    title6.text = "Conclusioni e Raccomandazioni"
    title6.text_frame.paragraphs[0].font.size = Pt(32)
    title6.text_frame.paragraphs[0].font.bold = True
    title6.text_frame.paragraphs[0].font.color.rgb = RGBColor(44, 62, 80)
    
    # Bullet points
    bullet_box = slide6.shapes.add_textbox(
        Inches(1), Inches(2),
        Inches(8), Inches(4.5)
    )
    text_frame = bullet_box.text_frame
    text_frame.word_wrap = True
    
    points = [
        "🎯 Ottimizzare il personale nelle fasce orarie 19:00-21:00",
        "📅 Promozioni speciali nei giorni infrasettimanali per aumentare l'affluenza",
        "👥 Preparare tavoli per 2-4 persone come configurazione standard",
        "📈 Monitorare costantemente le tendenze per adattare l'offerta",
        "✨ Il sistema di prenotazione online migliora l'efficienza gestionale"
    ]
    
    for point in points:
        p = text_frame.add_paragraph()
        p.text = point
        p.level = 0
        p.font.size = Pt(20)
        p.space_after = Pt(18)
        p.font.color.rgb = RGBColor(52, 73, 94)
    
    # Salva la presentazione
    output_path = os.path.join(script_dir, 'output', 'Analisi_Prenotazioni_Ristorante.pptx')
    prs.save(output_path)
    print(f"✅ Presentazione PowerPoint creata: {output_path}")
    return output_path

if __name__ == "__main__":
    print("📊 Creazione presentazione PowerPoint...")
    create_presentation()