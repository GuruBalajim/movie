/* app.js - CineVerse Global Logic */

// --- Global Variables & Initialization ---
document.addEventListener('DOMContentLoaded', () => {
    // Remove loading screen
    setTimeout(() => {
        document.getElementById('loader').style.opacity = '0';
        setTimeout(() => {
            document.getElementById('loader').style.display = 'none';
        }, 500);
    }, 1000);

    // Navbar Scroll Effect
    window.addEventListener('scroll', () => {
        const nav = document.getElementById('navbar');
        if (window.scrollY > 50) {
            nav.classList.add('scrolled');
        } else {
            nav.classList.remove('scrolled');
        }
    });

    // Theme Toggle
    const themeBtn = document.getElementById('themeToggle');
    if (localStorage.getItem('theme') === 'light') {
        document.body.classList.add('light-mode');
        themeBtn.innerHTML = '<i class="fa-solid fa-sun"></i>';
    }

    themeBtn.addEventListener('click', () => {
        document.body.classList.toggle('light-mode');
        if (document.body.classList.contains('light-mode')) {
            localStorage.setItem('theme', 'light');
            themeBtn.innerHTML = '<i class="fa-solid fa-sun"></i>';
        } else {
            localStorage.setItem('theme', 'dark');
            themeBtn.innerHTML = '<i class="fa-solid fa-moon"></i>';
        }
    });

    // Location Auto-Popup
    if (!sessionStorage.getItem('userLocation')) {
        setTimeout(() => {
            openLocationModal();
        }, 3000);
    } else {
        document.getElementById('locationDisplayBtn').innerHTML = `<i class="fa-solid fa-location-dot"></i> ${sessionStorage.getItem('userLocation')}`;
    }

    // Check Login Status
    checkLoginStatus();

    // Init Hero Slider
    initHeroSlider();

    // Init Countdowns
    initCountdowns();

    // Live Search
    setupLiveSearch();
});


// --- Modals & Utility Functions ---

function openModal(id) {
    document.getElementById(id).classList.add('active');
}

function closeModal(id) {
    document.getElementById(id).classList.remove('active');
}

function showToast(message, type = 'info') {
    const container = document.getElementById('toastContainer');
    const toast = document.createElement('div');
    toast.className = 'toast';

    let icon = '<i class="fa-solid fa-info-circle"></i>';
    if (type === 'success') icon = '<i class="fa-solid fa-check-circle" style="color: #4CAF50;"></i>';
    if (type === 'error') icon = '<i class="fa-solid fa-exclamation-circle" style="color: var(--primary-color);"></i>';

    toast.innerHTML = `${icon} <span>${message}</span>`;
    container.appendChild(toast);

    setTimeout(() => {
        toast.remove();
    }, 3500);
}


// --- Location Management ---

function openLocationModal() {
    openModal('locationModal');
}

function setLocation(city) {
    sessionStorage.setItem('userLocation', city);
    document.getElementById('locationDisplayBtn').innerHTML = `<i class="fa-solid fa-location-dot"></i> ${city}`;
    closeModal('locationModal');
    showToast(`Location set to ${city}`, 'success');
}


// --- Authentication / Role Management ---

function openLoginModal() {
    openModal('loginModal');
}

function handleLogin(e) {
    e.preventDefault();
    const email = document.getElementById('emailInput').value.toLowerCase();
    const pass = document.getElementById('passwordInput').value;
    const errorMsg = document.getElementById('loginError');

    let role = 'Customer';
    let user = email.split('@')[0];
    let isValid = false;

    // Dummy Validation
    if (email === 'admin@cineverse.com' && pass === 'admin123') {
        role = 'Admin';
        isValid = true;
    } else if (email === 'vendor@cineverse.com' && pass === 'vendor123') {
        role = 'Vendor';
        isValid = true;
    } else if (email && pass) { // Treat any other valid-looking input as customer
        role = 'Customer';
        isValid = true;
    }

    if (isValid) {
        sessionStorage.setItem('userRole', role);
        sessionStorage.setItem('userName', user);

        errorMsg.style.display = 'none';
        closeModal('loginModal');
        showToast(`Logged in successfully`, 'success');
        checkLoginStatus();

        // Removed auto-redirect. Navigation happens by clicking the dashboard button.

    } else {
        errorMsg.style.display = 'block';
    }
}

function checkLoginStatus() {
    const role = sessionStorage.getItem('userRole');
    const name = sessionStorage.getItem('userName');
    const loginBtn = document.getElementById('loginBtnBtn');
    const userMenu = document.getElementById('userMenu');
    const nameDisplay = document.getElementById('userNameDisplay');
    const dashboardLink = document.getElementById('dashboardLink');

    if (role && name) {
        if (loginBtn) loginBtn.style.display = 'none';
        if (userMenu) {
            userMenu.style.display = 'flex';
            nameDisplay.textContent = `Hi, ${name}`;
            if (dashboardLink) {
                if (role === 'Admin') {
                    dashboardLink.style.display = 'inline-flex';
                    dashboardLink.href = 'admin-dashboard.html';
                    dashboardLink.innerHTML = '<i class="fa-solid fa-user-tie"></i> Admin Panel';
                } else if (role === 'Vendor') {
                    dashboardLink.style.display = 'inline-flex';
                    dashboardLink.href = 'vendor-dashboard.html';
                    dashboardLink.innerHTML = '<i class="fa-solid fa-store"></i> Vendor Panel';
                } else {
                    dashboardLink.style.display = 'none'; // Customers don't have a dashboard link yet
                }
            }
        }
    } else {
        if (loginBtn) loginBtn.style.display = 'block';
        if (userMenu) userMenu.style.display = 'none';
    }
}

function logout() {
    sessionStorage.removeItem('userRole');
    sessionStorage.removeItem('userName');
    checkLoginStatus();
    showToast('Logged out successfully');
    // If on dashboard, redirect to home
    if (window.location.pathname.includes('dashboard')) {
        window.location.href = 'index.html';
    }
}


// --- Hero Slider Auto-run ---
function initHeroSlider() {
    const slides = document.querySelectorAll('.slide');
    if (slides.length === 0) return;

    let currentSlide = 0;

    setInterval(() => {
        slides[currentSlide].classList.remove('active');
        currentSlide = (currentSlide + 1) % slides.length;
        slides[currentSlide].classList.add('active');
    }, 5000);
}


// --- Movie Hover/Click Modal ---
// Mock Database
const movieDB = {
    3: { title: "Leo", director: "Lokesh Kanagaraj", cast: "Vijay, Trisha, Sanjay Dutt", story: "Parthiban is a mild-mannered cafe owner in Kashmir, who fends off a gang of murderous thugs and gains attention from a drug cartel claiming he was once a part of them.", img: "https://images.unsplash.com/photo-1616530940355-351fabd9524b?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" },
    4: { title: "Avatar: The Way of Water", director: "James Cameron", cast: "Sam Worthington, Zoe Saldaña", story: "Jake Sully lives with his newfound family formed on the extrasolar moon Pandora. Once a familiar threat returns to finish what was previously started, Jake must work with Neytiri and the army of the Na'vi race to protect their home.", img: "https://images.unsplash.com/photo-1533613220915-609f661a6fe1?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" },
    5: { title: "John Wick: Chapter 4", director: "Chad Stahelski", cast: "Keanu Reeves, Donnie Yen", story: "John Wick uncovers a path to defeating The High Table. But before he can earn his freedom, Wick must face off against a new enemy with powerful alliances across the globe.", img: "https://images.unsplash.com/photo-1574267432553-4b40579507f1?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" },
    6: { title: "Spider-Man: Across the Spider-Verse", director: "Joaquim Dos Santos", cast: "Shameik Moore, Hailee Steinfeld", story: "Miles Morales catapults across the Multiverse, where he encounters a team of Spider-People charged with protecting its very existence.", img: "https://images.unsplash.com/photo-1608889175123-8ee362201f81?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" },
    7: { title: "The Batman", director: "Matt Reeves", cast: "Robert Pattinson, Zoë Kravitz", story: "When a sadistic serial killer begins murdering key political figures in Gotham, Batman is forced to investigate the city's hidden corruption and question his family's involvement.", img: "https://images.unsplash.com/photo-1509347528160-9a9e33742cdb?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80" }
};

function openMovieModal(id, title, genre, rating) {
    const data = movieDB[id];
    if (!data) return;

    document.getElementById('popupTitle').textContent = data.title;
    document.getElementById('popupGenre').textContent = genre;
    document.getElementById('popupRating').innerHTML = `<i class="fa-solid fa-star"></i> ${rating}`;
    document.getElementById('popupStory').textContent = data.story;
    document.getElementById('popupDirector').textContent = data.director;
    document.getElementById('popupCast').textContent = data.cast;
    document.getElementById('popupImageFallback').style.backgroundImage = `url('${data.img}')`;
    document.getElementById('popupBookBtn').href = `movie-details.html?id=${id}`;

    openModal('moviePopupModal');
}

function openTrailer(url) {
    // Simplification for demo: just redirect or open new tab. 
    // In full implementation, replace popupImageFallback with iframe.
    window.open(url, '_blank');
}


// --- Utility: Copy Coupon ---
function copyCoupon(code) {
    navigator.clipboard.writeText(code);
    showToast(`Coupon ${code} copied!`, 'success');
}


// --- Countdowns ---
function initCountdowns() {
    const elements = document.querySelectorAll('.countdown');

    elements.forEach(el => {
        const targetDateStr = el.getAttribute('data-date');
        const targetDate = new Date(targetDateStr).getTime();

        setInterval(() => {
            const now = new Date().getTime();
            const distance = targetDate - now;

            if (distance < 0) {
                el.innerHTML = "Released!";
                return;
            }

            const days = Math.floor(distance / (1000 * 60 * 60 * 24));
            const hours = Math.floor((distance % (1000 * 60 * 60 * 24)) / (1000 * 60 * 60));

            el.innerHTML = `${days}d ${hours}h`;
        }, 1000);
    });
}


// --- Live Search ---
function setupLiveSearch() {
    const input = document.getElementById('movieSearch');
    const resultsContainer = document.getElementById('searchResults');
    const voiceBtn = document.getElementById('voiceSearchBtn');

    if (!input || !resultsContainer) return;

    const mockSearchData = Object.keys(movieDB).map(key => ({
        id: key,
        title: movieDB[key].title,
        img: movieDB[key].img
    }));

    input.addEventListener('input', (e) => {
        const query = e.target.value.toLowerCase();
        resultsContainer.innerHTML = '';

        if (query.length < 2) {
            resultsContainer.classList.remove('active');
            return;
        }

        const matches = mockSearchData.filter(m => m.title.toLowerCase().includes(query));

        if (matches.length > 0) {
            matches.forEach(m => {
                const div = document.createElement('div');
                div.className = 'search-item';
                div.innerHTML = `
                    <img src="${m.img}" alt="${m.title}">
                    <span>${m.title}</span>
                `;
                div.onclick = () => {
                    window.location.href = `movie-details.html?id=${m.id}`;
                };
                resultsContainer.appendChild(div);
            });
            resultsContainer.classList.add('active');
        } else {
            resultsContainer.innerHTML = '<div style="padding: 10px; color: var(--text-muted); text-align: center;">No results found</div>';
            resultsContainer.classList.add('active');
        }
    });

    // Close search on outside click
    document.addEventListener('click', (e) => {
        if (!input.contains(e.target) && !resultsContainer.contains(e.target)) {
            resultsContainer.classList.remove('active');
        }
    });

    // Dummy Voice Search
    if (voiceBtn) {
        voiceBtn.addEventListener('click', () => {
            showToast('Listening...', 'info');
            setTimeout(() => {
                input.value = "Avatar";
                input.dispatchEvent(new Event('input'));
                showToast('Found "Avatar"', 'success');
            }, 2000);
        });
    }
}
