import sys
import os
from datetime import datetime, timedelta

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.database import SessionLocal
from app.models.booking import Booking
from app.models.booking_status import BookingStatus
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def analyze_bookings():
    db = SessionLocal()
    
    # Create output directory if it doesn't exist
    script_dir = os.path.dirname(__file__)
    output_dir = os.path.join(script_dir, 'output')
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
    
    try:
        # Booking query of the last 3 months
        end_date = datetime.now().date()
        start_date = end_date - timedelta(days=90)
        
        bookings = db.query(Booking).filter(
            Booking.date >= start_date,
            Booking.date <= end_date,
            Booking.status != BookingStatus.CANCELLATA
        ).all()
        
        print(f"Analisi di {len(bookings)} prenotazioni")
        
        # Dataframe Conversion
        data = []
        for b in bookings:
            data.append({
                'date': b.date,
                'time': b.time,
                'day_of_week': b.day_of_week,
                'guests': b.guests,
                'table_id': b.table_id,
                'table_capacity': b.table.capacity,
                'status': b.status.value
            })
        
        df = pd.DataFrame(data)
        
        # Create Visuals
        create_visualizations(df)
        
        print("✅ Analisi completata! Grafici salvati nella cartella Analytics/output/")
        
    except Exception as e:
        print(f"Errore: {e}")
    finally:
        db.close()

def create_visualizations(df):
    plt.style.use('seaborn-v0_8-darkgrid')
    
    # 1. Occupazione media per fascia oraria
    fig1, ax1 = plt.subplots(figsize=(12, 6))
    
    df['hour'] = df['time'].apply(lambda x: x.hour)
    hourly_bookings = df.groupby('hour').size()
    
    colors = ['#3498db' if h < 15 else '#e74c3c' for h in hourly_bookings.index]
    bars = ax1.bar(hourly_bookings.index, hourly_bookings.values, color=colors, alpha=0.7, edgecolor='black')
    
    ax1.set_xlabel('Fascia Oraria', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Numero di Prenotazioni', fontsize=12, fontweight='bold')
    ax1.set_title('Occupazione Media dei Tavoli per Fascia Oraria\n(Ultimi 3 Mesi)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax1.grid(True, alpha=0.3, linestyle='--')
    
    # Aggiungi etichette sulle barre
    for bar in bars:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontweight='bold')
    
    ax1.set_xticks(hourly_bookings.index)
    ax1.set_xticklabels([f'{h}:00' for h in hourly_bookings.index], rotation=45)
    
    plt.tight_layout()
    script_dir = os.path.dirname(__file__)
    output_path = os.path.join(script_dir, 'output', 'occupazione_oraria.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print("✓ Grafico 1: Occupazione oraria salvato")
    plt.close()
    
    # 2. Prenotazioni per giorno della settimana
    fig2, ax2 = plt.subplots(figsize=(12, 6))
    
    giorni_order = ['Lunedì', 'Martedì', 'Mercoledì', 'Giovedì', 'Venerdì', 'Sabato', 'Domenica']
    weekly_bookings = df['day_of_week'].value_counts().reindex(giorni_order, fill_value=0)
    
    colors_week = ['#95a5a6', '#95a5a6', '#95a5a6', '#95a5a6', '#f39c12', '#e74c3c', '#e74c3c']
    bars = ax2.bar(range(len(weekly_bookings)), weekly_bookings.values, 
                   color=colors_week, alpha=0.8, edgecolor='black')
    
    ax2.set_xlabel('Giorno della Settimana', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Numero di Prenotazioni', fontsize=12, fontweight='bold')
    ax2.set_title('Distribuzione Prenotazioni per Giorno della Settimana\n(Ultimi 3 Mesi)', 
                  fontsize=14, fontweight='bold', pad=20)
    ax2.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    ax2.set_xticks(range(len(weekly_bookings)))
    ax2.set_xticklabels(weekly_bookings.index, rotation=45, ha='right')
    
    plt.tight_layout()
    script_dir = os.path.dirname(__file__)
    output_path = os.path.join(script_dir, 'output', 'prenotazioni_settimanali.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print("✓ Grafico 2: Prenotazioni settimanali salvato")
    plt.close()
    
    # 3. Tendenze negli ultimi 3 mesi
    fig3, ax3 = plt.subplots(figsize=(14, 6))
    
    df['date'] = pd.to_datetime(df['date'])
    daily_bookings = df.groupby('date').size()
    
    # Moving average
    ma_7 = daily_bookings.rolling(window=7, center=True).mean()
    
    ax3.plot(daily_bookings.index, daily_bookings.values, 
            marker='o', linestyle='-', linewidth=1, markersize=4,
            alpha=0.5, color='#3498db', label='Prenotazioni Giornaliere')
    
    ax3.plot(ma_7.index, ma_7.values, 
            linewidth=3, color='#e74c3c', label='Media Mobile (7 giorni)')
    
    ax3.set_xlabel('Data', fontsize=12, fontweight='bold')
    ax3.set_ylabel('Numero di Prenotazioni', fontsize=12, fontweight='bold')
    ax3.set_title('Tendenza Prenotazioni negli Ultimi 3 Mesi', 
                  fontsize=14, fontweight='bold', pad=20)
    ax3.grid(True, alpha=0.3, linestyle='--')
    ax3.legend(loc='upper left', fontsize=10, framealpha=0.9)
    
    plt.xticks(rotation=45, ha='right')
    plt.tight_layout()
    script_dir = os.path.dirname(__file__)
    output_path = os.path.join(script_dir, 'output', 'tendenze_3_mesi.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print("✓ Grafico 3: Tendenze 3 mesi salvato")
    plt.close()
    
    # 4. Distribuzione ospiti
    fig4, ax4 = plt.subplots(figsize=(10, 6))
    
    guest_dist = df['guests'].value_counts().sort_index()
    
    bars = ax4.bar(guest_dist.index, guest_dist.values, 
                   color='#2ecc71', alpha=0.7, edgecolor='black')
    
    ax4.set_xlabel('Numero di Ospiti', fontsize=12, fontweight='bold')
    ax4.set_ylabel('Frequenza', fontsize=12, fontweight='bold')
    ax4.set_title('Distribuzione per Numero di Ospiti', 
                  fontsize=14, fontweight='bold', pad=20)
    ax4.grid(True, alpha=0.3, linestyle='--', axis='y')
    
    for bar in bars:
        height = bar.get_height()
        ax4.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom', fontweight='bold')
    
    plt.tight_layout()
    script_dir = os.path.dirname(__file__)
    output_path = os.path.join(script_dir, 'output', 'distribuzione_ospiti.png')
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    print("✓ Grafico 4: Distribuzione ospiti salvato")
    plt.close()

if __name__ == "__main__":
    print("Avvio analisi dati prenotazioni...")
    analyze_bookings()