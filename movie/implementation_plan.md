# CineVerse – Smart Movie Booking Platform

Complete full-stack Movie Ticket Booking System with a modern cinematic frontend and a separate Python console-based backend.

## Architecture Overview

- **Frontend**: Pure HTML + CSS + JS (no React, no Node.js)
- **Backend**: Pure Python + PyMySQL (PDBC-style console outputs)
- **No API bridge**: Frontend and backend are entirely separate; backend simulates operations via console print statements

---

## Folder Structure

```
c:\Users\GURUBALAJI.M\Desktop\movie\
├── frontend/
│   ├── index.html              # Homepage (movie discovery, no login required)
│   ├── movie-details.html      # Movie details + theater list
│   ├── seat-booking.html       # 3D seat selection UI
│   ├── admin-dashboard.html    # Admin control panel
│   ├── vendor-dashboard.html   # Vendor management panel
│   ├── style.css               # Global cinematic CSS (dark + neon theme)
│   └── app.js                  # All frontend JS logic
└── backend/
    ├── main.py                 # Main entry (menu-driven console app)
    ├── database.py             # MySQL connection via PyMySQL
    ├── schema.sql              # All CREATE TABLE statements + sample data
    ├── auth.py                 # Login / role validation module
    ├── movies.py               # Add/Edit/Delete/View movies
    ├── bookings.py             # Book/Cancel seats, booking summary
    ├── payments.py             # Simulate UPI/Card/Cash payments
    ├── snacks.py               # Snack inventory management
    ├── revenue.py              # Daily/Monthly/Theater revenue reports
    └── employees.py            # Employee management + best performer
```

---

## Proposed Changes

### Frontend – index.html
- Full-width Hero banner auto-sliding carousel (3 trending movies)
- Location popup auto-fires after 3 seconds (sessionStorage)
- Navbar: Login button, Profile button, Admin/Vendor redirect (role-based)
- Trending Movies horizontal scroll with glassmorphism cards
- Quick Booking sidebar
- Now Showing grid section
- Upcoming Movies with countdown timers
- Movie card hover → animated popup/modal with cast, crew, trailer, screenshots, reviews
- AI Recommendation UI section (static UI)
- Live movie search with voice search UI
- Dark/Light mode toggle
- Offer coupon section + Loyalty Points UI
- Notification toast messages
- Animated loading screen

### Frontend – movie-details.html
- Movie poster + metadata (IMAX/3D tags, language selector)
- Theater list with locations, dates, timings, seat availability
- Dynamic price display
- Links to seat-booking.html

### Frontend – seat-booking.html
- 3D perspective screen view at top
- Seat grid: VIP / Premium / Normal categories
- Color coding: Available (gray), Selected (neon red), Booked (dark)
- Select/unselect seats → live total amount update
- Date + time selectors
- Exit door indicators
- Zoom effect on seat layout
- "Proceed" → Payment popup (checks login via sessionStorage)
- Payment popup: UPI / Card / Net Banking / Wallet tabs
- Ticket summary with GST + convenience fee
- Post-payment: Ticket popup with QR code + Booking ID + Download button
- Admin extras: Cash payment + Print ticket

### Frontend – admin-dashboard.html
- Sidebar navigation
- Dashboard: Total bookings, Revenue (daily/weekly/monthly), animated charts UI
- Movie management (Add/Edit/Delete)
- Theater + Show management
- Snack inventory
- User management, Booking management
- Reports section with progress bars
- Notification panel

### Frontend – vendor-dashboard.html
- Sidebar navigation
- Top movie revenue cards
- Employee management table
- Meetings page
- Best performer widget
- Advertisement management
- Theater status + Screen management
- Food counter management
- Live booking tracking (animated)
- Occupancy analytics

### Frontend – style.css
- CSS variables for neon red, dark blue, black
- Glassmorphism card mixin
- 3D hover transforms
- Smooth transitions & micro-animations
- Loading spinner / skeleton screens
- Responsive breakpoints
- Dark/Light mode classes

### Frontend – app.js
- sessionStorage management (location, role, user)
- Login modal logic (Admin/Vendor credential check)
- Location popup logic
- Movie search (live filter + voice search API)
- Seat selection engine
- Payment flow controller
- Ticket/QR code generator (canvas)
- Toast notification system
- Dark/Light mode toggle
- Countdown timer for upcoming movies
- Coupon validation logic

---

### Backend – database.py
- PyMySQL connection to MySQL
- Connection helper function

### Backend – schema.sql
- `users` table
- `movies` table
- `theaters` table
- `bookings` table
- `payments` table
- `snacks` table
- `employees` table
- `revenue` table
- Sample INSERT data

### Backend – auth.py
- Admin login validation (hardcoded + DB lookup)
- Vendor login validation
- Role checking

### Backend – movies.py
- Add movie, Delete movie, Update movie, View all movies

### Backend – bookings.py
- Book seats, Cancel booking, Show booking summary

### Backend – payments.py
- Simulate Card / UPI / Cash payment with console prints

### Backend – snacks.py
- Add snacks, Update inventory, View stock

### Backend – revenue.py
- Daily revenue, Monthly revenue, Theater revenue reports

### Backend – employees.py
- Add employee, View best performer, Salary details

### Backend – main.py
- Main menu-driven console application tying all modules together

---

## Verification Plan

### Frontend
- Open index.html in browser → verify hero slider, location popup, movie cards
- Click movie card → verify modal popup with cast/crew/trailer
- Login as Admin → verify dashboard redirect button appears
- Go to seat-booking.html → verify seat grid, selection, payment popup, ticket generation

### Backend
- Run `python main.py` → verify menu navigation
- Test each module with sample data → verify console outputs match spec
- Verify MySQL table creation via schema.sql

