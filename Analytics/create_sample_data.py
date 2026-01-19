"""
Script to create sample data for testing the restaurant booking system frontend
"""
import sys
import os
import io
from datetime import datetime, date, time, timedelta
import random
from sqlalchemy.orm import Session

# Add backend directory to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

from app.database import SessionLocal, init_db
from app.models.table import Table
from app.models.customer import Customer
from app.models.booking import Booking
from app.models.booking_status import BookingStatus

# Set UTF-8 encoding for stdout to handle emojis and special characters
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')


def clear_existing_data(db: Session):
    """Clear all existing data from tables"""
    print("Clearing existing data...")
    db.query(Booking).delete()
    db.query(Customer).delete()
    db.query(Table).delete()
    db.commit()
    print("[OK] Existing data cleared")


def create_sample_tables(db: Session):
    """Create sample restaurant tables"""
    print("\nCreating sample tables...")
    
    tables_data = [
        {"number": 1, "capacity": 2},
        {"number": 2, "capacity": 2},
        {"number": 3, "capacity": 4},
        {"number": 4, "capacity": 4},
        {"number": 5, "capacity": 4},
        {"number": 6, "capacity": 6},
        {"number": 7, "capacity": 6},
        {"number": 8, "capacity": 8},
        {"number": 9, "capacity": 2},
        {"number": 10, "capacity": 4},
        {"number": 11, "capacity": 6},
        {"number": 12, "capacity": 8},
    ]
    
    tables = []
    for table_data in tables_data:
        table = Table(**table_data)
        db.add(table)
        tables.append(table)
    
    db.commit()
    print(f"[OK] Created {len(tables)} tables")
    return tables


def create_sample_customers(db: Session):
    """Create sample customers"""
    print("\nCreating sample customers...")
    
    customers_data = [
        {"name": "Mario Rossi", "phone": "+393331234567", "email": "mario.rossi@email.com"},
        {"name": "Laura Bianchi", "phone": "+393332345678", "email": "laura.bianchi@email.com"},
        {"name": "Giuseppe Verdi", "phone": "+393333456789", "email": "giuseppe.verdi@email.com"},
        {"name": "Anna Ferrari", "phone": "+393334567890", "email": "anna.ferrari@email.com"},
        {"name": "Paolo Romano", "phone": "+393335678901", "email": "paolo.romano@email.com"},
        {"name": "Francesca Marino", "phone": "+393336789012", "email": "francesca.marino@email.com"},
        {"name": "Marco Esposito", "phone": "+393337890123", "email": "marco.esposito@email.com"},
        {"name": "Giulia Russo", "phone": "+393338901234", "email": "giulia.russo@email.com"},
        {"name": "Alessandro Conti", "phone": "+393339012345", "email": "alessandro.conti@email.com"},
        {"name": "Valentina Greco", "phone": "+393330123456", "email": "valentina.greco@email.com"},
        {"name": "Luca Fontana", "phone": "+393341234567", "email": "luca.fontana@email.com"},
        {"name": "Elena Ricci", "phone": "+393342345678", "email": "elena.ricci@email.com"},
        {"name": "Stefano Barbieri", "phone": "+393343456789", "email": "stefano.barbieri@email.com"},
        {"name": "Chiara Lombardi", "phone": "+393344567890", "email": "chiara.lombardi@email.com"},
        {"name": "Roberto Galli", "phone": "+393345678901", "email": "roberto.galli@email.com"},
    ]
    
    customers = []
    for customer_data in customers_data:
        customer = Customer(**customer_data)
        db.add(customer)
        customers.append(customer)
    
    db.commit()
    print(f"[OK] Created {len(customers)} customers")
    return customers


def create_sample_bookings(db: Session, tables, customers):
    """Create sample bookings for different dates and times"""
    print("\nCreating sample bookings...")
    
    # Define time slots for bookings
    time_slots = [
        time(12, 0),  # 12:00 - lunch
        time(12, 30), # 12:30 - lunch
        time(13, 0),  # 13:00 - lunch
        time(13, 30), # 13:30 - lunch
        time(19, 0),  # 19:00 - dinner
        time(19, 30), # 19:30 - dinner
        time(20, 0),  # 20:00 - dinner
        time(20, 30), # 20:30 - dinner
        time(21, 0),  # 21:00 - dinner
    ]
    
    # Day names in Italian
    day_names = {
        0: "Lunedì",
        1: "Martedì",
        2: "Mercoledì",
        3: "Giovedì",
        4: "Venerdì",
        5: "Sabato",
        6: "Domenica"
    }
    
    statuses = [
        BookingStatus.IN_ATTESA,
        BookingStatus.CONFERMATA,
        BookingStatus.COMPLETATA,
        BookingStatus.CANCELLATA,
    ]
    
    bookings = []
    today = date.today()
    
    # Create bookings for the past 7 days, today, and next 14 days
    for day_offset in range(-7, 15):
        booking_date = today + timedelta(days=day_offset)
        day_of_week = day_names[booking_date.weekday()]
        
        # Create 3-8 bookings per day
        num_bookings = random.randint(3, 8)
        
        # Select random tables and customers for this day
        used_table_time_combos = set()
        
        for _ in range(num_bookings):
            # Try to find a unique table-time combination
            max_attempts = 20
            for attempt in range(max_attempts):
                table = random.choice(tables)
                booking_time = random.choice(time_slots)
                
                combo = (table.id, booking_time)
                if combo not in used_table_time_combos:
                    used_table_time_combos.add(combo)
                    break
            else:
                # If we couldn't find a unique combo, skip this booking
                continue
            
            customer = random.choice(customers)
            
            # Determine status based on date
            if day_offset < -1:
                # Past bookings - mostly completed or cancelled
                status = random.choice([BookingStatus.COMPLETATA, BookingStatus.COMPLETATA, BookingStatus.CANCELLATA])
            elif day_offset == -1 or day_offset == 0:
                # Yesterday and today - mix of confirmed and in progress
                status = random.choice([BookingStatus.CONFERMATA, BookingStatus.CONFERMATA, BookingStatus.IN_ATTESA])
            else:
                # Future bookings - mostly confirmed or pending
                status = random.choice([BookingStatus.CONFERMATA, BookingStatus.CONFERMATA, BookingStatus.IN_ATTESA, BookingStatus.IN_ATTESA])
            
            # Determine number of guests based on table capacity
            max_guests = table.capacity
            guests = random.randint(1, max_guests)
            
            booking = Booking(
                customer_id=customer.id,
                table_id=table.id,
                date=booking_date,
                day_of_week=day_of_week,
                time=booking_time,
                guests=guests,
                status=status,
                created_at=datetime.now() - timedelta(days=max(0, -day_offset)),
                updated_at=datetime.now() - timedelta(days=max(0, -day_offset))
            )
            
            db.add(booking)
            bookings.append(booking)
    
    db.commit()
    print(f"[OK] Created {len(bookings)} bookings")
    return bookings


def print_statistics(db: Session):
    """Print statistics about the created data"""
    print("\n" + "="*60)
    print("DATABASE STATISTICS")
    print("="*60)
    
    # Tables
    tables_count = db.query(Table).count()
    print(f"\nTables: {tables_count}")
    for table in db.query(Table).order_by(Table.number).all():
        print(f"   Table {table.number}: {table.capacity} seats")
    
    # Customers
    customers_count = db.query(Customer).count()
    print(f"\nCustomers: {customers_count}")
    
    # Bookings by status
    print(f"\nBookings:")
    total_bookings = db.query(Booking).count()
    print(f"   Total: {total_bookings}")
    
    for status in BookingStatus:
        count = db.query(Booking).filter(Booking.status == status).count()
        print(f"   {status.value}: {count}")
    
    # Bookings by date range
    today = date.today()
    past_bookings = db.query(Booking).filter(Booking.date < today).count()
    today_bookings = db.query(Booking).filter(Booking.date == today).count()
    future_bookings = db.query(Booking).filter(Booking.date > today).count()
    
    print(f"\nBookings by time:")
    print(f"   Past: {past_bookings}")
    print(f"   Today: {today_bookings}")
    print(f"   Future: {future_bookings}")
    
    print("\n" + "="*60)


def main():
    """Main function to create all sample data"""
    print("="*60)
    print("RESTAURANT BOOKING SYSTEM - SAMPLE DATA CREATION")
    print("="*60)
    
    # Initialize database
    print("\nInitializing database...")
    init_db()
    print("[OK] Database initialized")
    
    # Create database session
    db = SessionLocal()
    
    try:
        # Clear existing data
        clear_existing_data(db)
        
        # Create sample data
        tables = create_sample_tables(db)
        customers = create_sample_customers(db)
        bookings = create_sample_bookings(db, tables, customers)
        
        # Print statistics
        print_statistics(db)
        
        print("\n[SUCCESS] Sample data created successfully!")
        print("You can now test the frontend with the sample data.")
        
    except Exception as e:
        print(f"\n[ERROR] Error creating sample data: {e}")
        import traceback
        traceback.print_exc()
        db.rollback()
        raise
    finally:
        db.close()


if __name__ == "__main__":
    main()

