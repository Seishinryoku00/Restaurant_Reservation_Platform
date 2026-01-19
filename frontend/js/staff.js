const API_URL = 'http://localhost:8000/api';
let currentView = 'today';
let allBookings = [];

document.addEventListener('DOMContentLoaded', async () => {
    if (!checkAuth()) {
        window.location.href = 'login.html';
        return;
    }

    await loadStaffInfo();
    setupEventListeners();
    await loadBookings();
});

function setupEventListeners() {
    document.querySelectorAll('.nav-link').forEach(link => {
        link.addEventListener('click', (e) => {
            e.preventDefault();
            document.querySelectorAll('.nav-link').forEach(l => l.classList.remove('active'));
            link.classList.add('active');
            currentView = link.dataset.view;
            handleViewChange();
        });
    });

    document.getElementById('logoutBtn').addEventListener('click', logout);
    document.getElementById('refreshBtn').addEventListener('click', loadBookings);
    document.getElementById('filterDate').addEventListener('change', filterByDate);
    document.getElementById('searchBtn').addEventListener('click', searchBookings);
    document.querySelector('.close').addEventListener('click', closeModal);
    document.getElementById('editForm').addEventListener('submit', updateBooking);

    const today = new Date().toISOString().split('T')[0];
    document.getElementById('filterDate').value = today;
}

async function loadStaffInfo() {
    try {
        const response = await fetch(`${API_URL}/staff/me`, {
            headers: {
                'Authorization': `Bearer ${localStorage.getItem('token')}`
            }
        });
        if (response.ok) {
            const data = await response.json();
            document.getElementById('staffName').textContent = data.name;
        }
    } catch (error) {
        console.error('Error loading staff info:', error);
    }
}

async function loadBookings() {
    try {
        const response = await fetch(`${API_URL}/bookings/`);
        if (!response.ok) throw new Error('Failed to load bookings');
        
        allBookings = await response.json();
        handleViewChange();
    } catch (error) {
        console.error('Error loading bookings:', error);
    }
}

function handleViewChange() {
    document.getElementById('searchContainer').style.display = 'none';
    document.getElementById('bookingsContainer').style.display = 'block';

    switch(currentView) {
        case 'today':
            document.getElementById('pageTitle').textContent = 'Prenotazioni di Oggi';
            displayTodayBookings();
            break;
        case 'all':
            document.getElementById('pageTitle').textContent = 'Tutte le Prenotazioni';
            displayAllBookings();
            break;
        case 'search':
            document.getElementById('pageTitle').textContent = 'Ricerca Prenotazioni';
            document.getElementById('searchContainer').style.display = 'block';
            document.getElementById('bookingsContainer').style.display = 'none';
            break;
    }
}

function displayTodayBookings() {
    const today = new Date().toISOString().split('T')[0];
    const todayBookings = allBookings.filter(b => b.date === today);
    displayBookings(todayBookings);
    updateStats(todayBookings);
}

function displayAllBookings() {
    displayBookings(allBookings);
    updateStats(allBookings);
}

function filterByDate() {
    const date = document.getElementById('filterDate').value;
    const filtered = allBookings.filter(b => b.date === date);
    displayBookings(filtered);
    updateStats(filtered);
}

function displayBookings(bookings) {
    const container = document.getElementById('bookingsContainer');
    
    if (bookings.length === 0) {
        container.innerHTML = '<div class="loading">Nessuna prenotazione trovata</div>';
        return;
    }

    const sorted = bookings.sort((a, b) => {
        const dateA = new Date(`${a.date}T${a.time}`);
        const dateB = new Date(`${b.date}T${b.time}`);
        return dateA - dateB;
    });

    container.innerHTML = sorted.map(booking => `
        <div class="booking-card status-${booking.status.replace(' ', '-')}">
            <div class="booking-header">
                <span class="booking-id">Prenotazione #${booking.id}</span>
                <span class="booking-status status-${booking.status.replace(' ', '-')}">${booking.status}</span>
            </div>
            <div class="booking-info">
                <div class="info-item">
                    <strong>Cliente</strong>
                    ${booking.customer.name}
                </div>
                <div class="info-item">
                    <strong>Telefono</strong>
                    ${booking.customer.phone}
                </div>
                <div class="info-item">
                    <strong>Data</strong>
                    ${formatDate(booking.date)}
                </div>
                <div class="info-item">
                    <strong>Orario</strong>
                    ${booking.time.substring(0, 5)}
                </div>
                <div class="info-item">
                    <strong>Tavolo</strong>
                    ${booking.table.number}
                </div>
                <div class="info-item">
                    <strong>Ospiti</strong>
                    ${booking.guests}
                </div>
            </div>
            <div class="booking-actions">
                <button class="btn btn-primary" onclick="editBooking(${booking.id})">Modifica</button>
                <button class="btn btn-danger" onclick="deleteBooking(${booking.id})">Cancella</button>
            </div>
        </div>
    `).join('');
}

function updateStats(bookings) {
    const today = new Date().toISOString().split('T')[0];
    const todayBookings = bookings.filter(b => b.date === today);
    
    document.getElementById('todayCount').textContent = todayBookings.length;
    document.getElementById('confirmedCount').textContent = 
        bookings.filter(b => b.status === 'Confermata').length;
    document.getElementById('pendingCount').textContent = 
        bookings.filter(b => b.status === 'In attesa').length;
    document.getElementById('completedCount').textContent = 
        bookings.filter(b => b.status === 'Completata').length;
}

async function searchBookings() {
    const phone = document.getElementById('searchPhone').value;
    if (!phone) return;

    try {
        const customer = await fetch(`${API_URL}/customers/phone/${encodeURIComponent(phone)}`);
        if (!customer.ok) {
            document.getElementById('searchResults').innerHTML = 
                '<p style="color: #e74c3c;">Cliente non trovato</p>';
            return;
        }

        const customerData = await customer.json();
        const response = await fetch(`${API_URL}/bookings/customer/${customerData.id}`);
        const bookings = await response.json();

        document.getElementById('searchResults').innerHTML = bookings.length > 0 
            ? bookings.map(b => `
                <div class="booking-card status-${b.status.replace(' ', '-')}">
                    <div class="booking-header">
                        <span class="booking-id">Prenotazione #${b.id}</span>
                        <span class="booking-status status-${b.status.replace(' ', '-')}">${b.status}</span>
                    </div>
                    <div class="booking-info">
                        <div class="info-item"><strong>Data</strong> ${formatDate(b.date)}</div>
                        <div class="info-item"><strong>Orario</strong> ${b.time.substring(0, 5)}</div>
                        <div class="info-item"><strong>Tavolo</strong> ${b.table.number}</div>
                        <div class="info-item"><strong>Ospiti</strong> ${b.guests}</div>
                    </div>
                    <div class="booking-actions">
                        <button class="btn btn-primary" onclick="editBooking(${b.id})">Modifica</button>
                    </div>
                </div>
            `).join('')
            : '<p>Nessuna prenotazione trovata per questo cliente</p>';
    } catch (error) {
        console.error('Error searching:', error);
    }
}

function editBooking(id) {
    const booking = allBookings.find(b => b.id === id);
    if (!booking) return;

    document.getElementById('editBookingId').value = booking.id;
    document.getElementById('editStatus').value = booking.status;
    document.getElementById('editDate').value = booking.date;
    document.getElementById('editTime').value = booking.time.substring(0, 5);
    document.getElementById('editGuests').value = booking.guests;

    document.getElementById('editModal').classList.add('show');
}

async function updateBooking(e) {
    e.preventDefault();

    const id = document.getElementById('editBookingId').value;
    const data = {
        status: document.getElementById('editStatus').value,
        date: document.getElementById('editDate').value,
        time: document.getElementById('editTime').value + ':00',
        guests: parseInt(document.getElementById('editGuests').value)
    };

    try {
        const response = await fetch(`${API_URL}/bookings/${id}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(data)
        });

        if (!response.ok) throw new Error('Update failed');

        closeModal();
        await loadBookings();
        alert('Prenotazione aggiornata con successo');
    } catch (error) {
        alert('Errore nell\'aggiornamento della prenotazione');
        console.error(error);
    }
}

async function deleteBooking(id) {
    if (!confirm('Sei sicuro di voler cancellare questa prenotazione?')) return;

    try {
        const response = await fetch(`${API_URL}/bookings/${id}`, {
            method: 'DELETE'
        });

        if (!response.ok) throw new Error('Delete failed');

        await loadBookings();
        alert('Prenotazione cancellata con successo');
    } catch (error) {
        alert('Errore nella cancellazione della prenotazione');
        console.error(error);
    }
}

function closeModal() {
    document.getElementById('editModal').classList.remove('show');
}

function formatDate(dateString) {
    const date = new Date(dateString + 'T00:00:00');
    return date.toLocaleDateString('it-IT', { 
        weekday: 'short', 
        year: 'numeric', 
        month: 'short', 
        day: 'numeric' 
    });
}

function logout() {
    localStorage.removeItem('token');
    window.location.href = 'login.html';
}