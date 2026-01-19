const API_URL = 'http://localhost:8000/api';

let selectedTableId = null;

document.addEventListener('DOMContentLoaded', () => {
    const today = new Date().toISOString().split('T')[0];
    document.getElementById('date').min = today;
    document.getElementById('date').value = today;

    document.getElementById('checkAvailability').addEventListener('click', checkAvailability);
    document.getElementById('bookingForm').addEventListener('submit', createBooking);
});

async function checkAvailability() {
    const date = document.getElementById('date').value;
    const time = document.getElementById('time').value;
    const guests = document.getElementById('guests').value;

    if (!date || !time || !guests) {
        showMessage('Compila tutti i campi per verificare la disponibilità', 'error');
        return;
    }

    try {
        const response = await fetch(`${API_URL}/bookings/check-availability`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify({
                date: date,
                time: time + ':00',
                guests: parseInt(guests)
            })
        });

        if (!response.ok) throw new Error('Errore nella verifica disponibilità');

        const tables = await response.json();
        displayAvailableTables(tables);
    } catch (error) {
        showMessage('Errore nella verifica della disponibilità', 'error');
        console.error(error);
    }
}

function displayAvailableTables(tables) {
    const container = document.getElementById('availableTables');
    container.innerHTML = '';

    if (tables.length === 0) {
        container.innerHTML = '<p style="color: #e74c3c; font-weight: 600;">Nessun tavolo disponibile per la data e orario selezionati.</p>';
        container.classList.add('show');
        document.getElementById('customerInfo').style.display = 'none';
        return;
    }

    const title = document.createElement('h3');
    title.textContent = 'Tavoli disponibili';
    container.appendChild(title);

    tables.forEach(table => {
        const card = document.createElement('div');
        card.className = 'table-card';
        card.innerHTML = `
            <strong>Tavolo ${table.number}</strong>
            <p>Capacità: ${table.capacity} persone</p>
        `;
        card.addEventListener('click', () => selectTable(table.id, card));
        container.appendChild(card);
    });

    container.classList.add('show');
}

function selectTable(tableId, element) {
    document.querySelectorAll('.table-card').forEach(card => {
        card.classList.remove('selected');
    });
    element.classList.add('selected');
    selectedTableId = tableId;
    document.getElementById('customerInfo').style.display = 'block';
}

async function createBooking(e) {
    e.preventDefault();

    if (!selectedTableId) {
        showMessage('Seleziona un tavolo disponibile', 'error');
        return;
    }

    const bookingData = {
        date: document.getElementById('date').value,
        time: document.getElementById('time').value + ':00',
        guests: parseInt(document.getElementById('guests').value),
        table_id: selectedTableId,
        customer_name: document.getElementById('name').value,
        customer_phone: document.getElementById('phone').value,
        customer_email: document.getElementById('email').value || null
    };

    try {
        const response = await fetch(`${API_URL}/bookings/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
            },
            body: JSON.stringify(bookingData)
        });

        if (!response.ok) throw new Error('Errore nella creazione della prenotazione');

        const booking = await response.json();
        showMessage('Prenotazione confermata con successo! ID: ' + booking.id, 'success');
        
        setTimeout(() => {
            document.getElementById('bookingForm').reset();
            document.getElementById('availableTables').innerHTML = '';
            document.getElementById('availableTables').classList.remove('show');
            document.getElementById('customerInfo').style.display = 'none';
            selectedTableId = null;
            const today = new Date().toISOString().split('T')[0];
            document.getElementById('date').value = today;
        }, 3000);
    } catch (error) {
        showMessage('Errore nella creazione della prenotazione', 'error');
        console.error(error);
    }
}

function showMessage(text, type) {
    const messageEl = document.getElementById('message');
    messageEl.textContent = text;
    messageEl.className = `message ${type} show`;
    
    setTimeout(() => {
        messageEl.classList.remove('show');
    }, 5000);
}