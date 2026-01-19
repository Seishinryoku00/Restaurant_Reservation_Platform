function checkAuth() {
    const token = localStorage.getItem('token');
    return token !== null;
}

function getAuthHeader() {
    const token = localStorage.getItem('token');
    return {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
    };
}