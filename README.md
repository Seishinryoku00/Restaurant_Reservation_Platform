# Sistema di Prenotazione Ristorante

Sistema completo di gestione prenotazioni per ristoranti con backend FastAPI e frontend web.

# Prerequisiti

Prima di iniziare, assicurati di avere installato:

- **Python 3.8+** - [Download Python](https://www.python.org/downloads/)
- **MySQL 8.0+** - [Download MySQL](https://dev.mysql.com/downloads/mysql/)
- **pip** - Gestione pacchetti Python (incluso con Python)

# Installazione e Configurazione

## Configurazione Database MySQL

### Avvia MySQL e crea il database:

```bash
# Accedi a MySQL
mysql -u root -p
# Inserie Password per collegamento a database nel file .env

# Crea il database
CREATE DATABASE restaurant_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;

# Esci da MySQL
EXIT;
```

# Configurazione Backend

## Naviga nella cartella backend:

```bash
cd backend
```

### Crea e attiva l'ambiente virtuale:

**Windows (PowerShell):**
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (CMD):**
```cmd
python -m venv .venv
.venv\Scripts\activate.bat
```

**Linux/Mac:**
```bash
python3 -m venv .venv
source .venv/bin/activate
```

### Installa le dipendenze:

```bash
pip install -r requirements.txt
```

#### Configura le variabili d'ambiente:

Modifica il file `.env` nella cartella `backend` con le proprie credenziali MySQL:

```env
# Database Configuration
DATABASE_URL=mysql+pymysql://root:TUA_PASSWORD@localhost:3306/restaurant_db

# JWT Configuration
SECRET_KEY=your-secret-key-change-this-in-production
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30

# Staff Credentials (default)
DEFAULT_STAFF_USERNAME=admin
DEFAULT_STAFF_PASSWORD=admin123
```

> **⚠️ IMPORTANTE:** Sostituisci `TUA_PASSWORD` con la password utente MySQL root.

# Popolare il Database

Il database viene popolato automaticamente all'avvio dell'applicazione grazie alla funzione `init_db()` che:

- Crea tutte le tabelle necessarie (customers, staff, tables, bookings, booking_status)
- Utilizza i modelli SQLAlchemy definiti nel progetto

**Le tabelle create sono:**

- `customers` - Informazioni clienti
- `staff` - Personale del ristorante
- `tables` - Tavoli disponibili
- `bookings` - Prenotazioni
- `booking_status` - Enum per stato prenotazione

## Avvio dell'Applicazione

### Backend (FastAPI)

#### Metodo 1 - Usando Uvicorn direttamente:

```bash
# Dalla cartella backend (con ambiente virtuale attivo)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

#### Metodo 2 - Usando Python:

```bash
# Dalla cartella backend (con ambiente virtuale attivo)
python -m app.main
```

Il backend sarà disponibile su:
- **API:** http://localhost:8000
- **Documentazione API (Swagger):** http://localhost:8000/docs
- **Documentazione API (ReDoc):** http://localhost:8000/redoc

### Frontend

Il frontend è una semplice applicazione HTML/CSS/JavaScript. Per avviarla:

#### Opzione 1 - Server HTTP Python:

```bash
# Dalla cartella frontend
python -m http.server 8080
```

Aprire browser su: http://localhost:8080/public/

#### Opzione 2 - Live Server (VS Code):

1. Installa l'estensione "Live Server" in VS Code
2. Fai clic destro su `frontend/public/index.html`
3. Seleziona "Open with Live Server"

#### Opzione 3 - Apri direttamente il file:

Apri il file `frontend/public/index.html` nel browser (doppio clic)

## Struttura del Progetto

```
paviolo_matteo_resturant_booking_system/
├── backend/
│   ├── app/
│   │   ├── models/          # Modelli database SQLAlchemy
│   │   ├── schemas/         # Schemi Pydantic per validazione
│   │   ├── routers/         # Endpoints API
│   │   ├── database.py      # Configurazione database
│   │   └── main.py          # Entry point applicazione
│   ├── .env                 # Variabili d'ambiente
│   └── requirements.txt     # Dipendenze Python
├── frontend/
│   ├── public/
│   │   └── index.html       # Pagina principale
│   ├── css/                 # Stili
│   └── js/                  # JavaScript
└── README.md
```

## 🔌 Endpoints API Disponibili

### Bookings (Prenotazioni)
- `GET /api/bookings` - Lista tutte le prenotazioni
- `POST /api/bookings` - Crea nuova prenotazione
- `GET /api/bookings/{id}` - Dettagli prenotazione
- `PUT /api/bookings/{id}` - Aggiorna prenotazione
- `DELETE /api/bookings/{id}` - Elimina prenotazione

### Tables (Tavoli)
- `GET /api/tables` - Lista tutti i tavoli
- `POST /api/tables` - Crea nuovo tavolo
- `GET /api/tables/{id}` - Dettagli tavolo
- `PUT /api/tables/{id}` - Aggiorna tavolo
- `DELETE /api/tables/{id}` - Elimina tavolo

### Customers (Clienti)
- `GET /api/customers` - Lista tutti i clienti
- `POST /api/customers` - Crea nuovo cliente
- `GET /api/customers/{id}` - Dettagli cliente
- `PUT /api/customers/{id}` - Aggiorna cliente
- `DELETE /api/customers/{id}` - Elimina cliente

### Staff (Personale)
- `GET /api/staff` - Lista tutto il personale
- `POST /api/staff` - Crea nuovo membro staff
- `GET /api/staff/{id}` - Dettagli staff
- `PUT /api/staff/{id}` - Aggiorna staff
- `DELETE /api/staff/{id}` - Elimina staff

## Test dell'API

### Usando Swagger UI:

1. Avvia il backend
2. Vai su http://localhost:8000/docs
3. Testa gli endpoints interattivamente

### Usando cURL:

```bash
# Test endpoint root
curl http://localhost:8000/

# Test health check
curl http://localhost:8000/health

# Lista prenotazioni
curl http://localhost:8000/api/bookings

# Crea nuova prenotazione
curl -X POST http://localhost:8000/api/bookings \
  -H "Content-Type: application/json" \
  -d '{"customer_id": 1, "table_id": 1, "booking_date": "2026-01-20", "booking_time": "19:00:00", "number_of_guests": 4}'
```

## Troubleshooting

### Errore: "Can't connect to MySQL server"

- Verifica che MySQL sia avviato: `mysql --version`
- Controlla le credenziali nel file `.env`
- Verifica che il database `restaurant_db` esista

### Errore: "No module named 'fastapi'"

- Assicurati che l'ambiente virtuale sia attivo
- Reinstalla le dipendenze: `pip install -r requirements.txt`

### Errore: "Port 8000 already in use"

- Cambia porta: `uvicorn app.main:app --port 8001`
- Oppure termina il processo sulla porta 8000

### Le tabelle non vengono create

- Verifica i log all'avvio dell'applicazione
- Controlla i permessi utente MySQL
- Verifica che il DATABASE_URL nel `.env` sia corretto

## Credenziali Default

- **Username Admin:** admin
- **Password Admin:** admin123

> **IMPORTANTE:** Cambiare queste credenziali in produzione!

## Note Aggiuntive

- Il backend usa SQLAlchemy ORM per la gestione del database
- Pydantic v2 per la validazione dei dati
- FastAPI per le API RESTful
- CORS abilitato per permettere richieste dal frontend

## Supporto

Per problemi o domande, controllare:
1. I log del backend nella console
2. La documentazione Swagger su `/docs`
3. I file di log di MySQL


## POWERPOINT E GRAFICI

I .png e .pptx generati da **generate_presentation.py** vengono esportati sulla cartella
**output** che si trobva all'interno della cartella **Analytics**

---

**Versione:** 1.0.0  
**Autore:** Paviolo Matteo  
**Data:** Gennaio 2026