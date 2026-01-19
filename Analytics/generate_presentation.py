"""
Master script to generate PowerPoint presentation with analytics charts.

This script orchestrates the complete workflow:
1. Checks for sample data in database
2. Generates analytics charts using matplotlib
3. Creates PowerPoint presentation with embedded charts

Usage:
    python generate_presentation.py
"""
import sys
import os

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.database import SessionLocal
from app.models.booking import Booking
from datetime import datetime, timedelta


def check_sample_data():
    """Check if there is sample data in the database"""
    db = SessionLocal()
    try:
        # Check for bookings in the last 3 months
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=90)
        
        bookings_count = db.query(Booking).filter(
            Booking.date >= start_date,
            Booking.date <= end_date
        ).count()
        
        return bookings_count
    finally:
        db.close()


def main():
    """Main workflow to generate presentation"""
    print("="*70)
    print("GENERAZIONE PRESENTAZIONE POWERPOINT CON ANALISI DATI")
    print("="*70)
    print()
    
    # Step 1: Check for sample data
    print("📊 Controllo dati di esempio nel database...")
    bookings_count = check_sample_data()
    
    if bookings_count == 0:
        print("⚠️  ATTENZIONE: Nessun dato trovato nel database!")
        print()
        print("Esegui prima lo script per popolare il database:")
        print("  python Analytics\\create_sample_data.py")
        print()
        return 1
    
    print(f"✅ Trovate {bookings_count} prenotazioni nel database")
    print()
    
    # Step 2: Generate analytics charts
    print("📈 Generazione grafici di analisi...")
    print("-" * 70)
    
    try:
        from analytics import analyze_bookings
        analyze_bookings()
        print()
    except Exception as e:
        print(f"❌ Errore durante la generazione dei grafici: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    # Step 3: Generate PowerPoint presentation
    print("📑 Creazione presentazione PowerPoint...")
    print("-" * 70)
    
    try:
        from presentation_generator import create_presentation
        output_path = create_presentation()
        print()
    except Exception as e:
        print(f"❌ Errore durante la creazione della presentazione: {e}")
        import traceback
        traceback.print_exc()
        return 1
    
    # Success!
    print()
    print("="*70)
    print("✅ COMPLETATO CON SUCCESSO!")
    print("="*70)
    print()
    print("File generati nella cartella Analytics/output/:")
    print("  • occupazione_oraria.png")
    print("  • prenotazioni_settimanali.png")
    print("  • tendenze_3_mesi.png")
    print("  • distribuzione_ospiti.png")
    print("  • Analisi_Prenotazioni_Ristorante.pptx")
    print()
    print("🎉 Presentazione pronta per la consegna finale!")
    print()
    
    return 0


if __name__ == "__main__":
    sys.exit(main())
