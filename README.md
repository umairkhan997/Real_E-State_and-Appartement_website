# KhanLiving – Smart Apartment & PG Booking System

## 📌 Project Overview

**KhanLiving** is a web-based apartment and PG rental platform designed to help users discover suitable monthly rental apartments, filter available properties, view apartment details, and submit booking requests.

The project combines a responsive frontend with a Flask backend and SQLite database. Users can browse apartments, filter and sort listings, calculate estimated rental costs, submit booking information, and send contact messages.

The application is built around a simple goal: **make finding and booking a comfortable monthly stay easier, faster, and more convenient.**

## 🎯 Purpose of the Project

The project is developed to provide a centralized online platform for users looking for furnished or comfortable apartments for extended/monthly stays.

It reduces the need for manual apartment searching and provides an interactive interface where users can:

- Explore available apartments.
- Filter apartments based on location, price, and amenities.
- Sort apartments according to price or rating.
- Select an apartment and submit a booking request.
- View a booking summary and estimated total cost.
- Contact the rental service through an online contact form.

## ✨ Key Features

### 🏠 Apartment Listing
The application displays apartment cards containing:

- Apartment name
- Location
- Monthly price
- Number of bedrooms
- Number of bathrooms
- Square footage
- Description
- Amenities
- Rating
- Apartment image

The current dataset contains six apartment listings. The data is maintained in JavaScript as an `apartmentsData` array.

### 🔎 Apartment Search & Filtering

Users can refine apartment listings using:

- Location filter
- Price range filter
- Amenities filter

The application also supports sorting by:

- Featured
- Price: Low to High
- Price: High to Low
- Top Rated

### 📅 Booking System

Users can submit a booking request by entering:

- Full name
- Email address
- Phone number
- Selected apartment
- Start date
- Rental duration in months

The frontend sends booking data to the Flask `/book` API, where it is stored in the SQLite database.

### 💰 Booking Cost Calculation

The frontend calculates the estimated rental cost using:

**Total Cost = Monthly Apartment Price × Rental Duration**

A booking summary modal displays the selected apartment, monthly cost, duration, start date, and estimated total cost.

### 📱 Responsive Design

The website is designed for desktop and mobile devices. A responsive navigation menu is provided for smaller screens.

### ⭐ Reviews Section

The website contains a customer review section displaying resident feedback and ratings.

### 📩 Contact System

Users can send their name, email, and message through the contact form. The frontend sends the information to the Flask `/contact` API.

### 🎨 Modern UI

The project uses:

- Tailwind CSS
- Font Awesome icons
- Google Fonts – Inter
- Custom CSS
- Responsive layouts
- Hover effects
- Animations
- Booking modal

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| HTML5 | Website structure and content |
| CSS3 | Custom styling and UI effects |
| JavaScript | Dynamic UI, filtering, sorting, booking logic and API requests |
| Python | Backend development |
| Flask | Web framework and REST API |
| SQLite | Booking data storage |
| Tailwind CSS | Responsive UI styling |
| Font Awesome | Icons |
| Google Fonts | Inter typography |

## 📂 Project Structure

```text
KhanLiving/
│
├── app.py
├── index.html
├── script.js
├── styles.css
├── bookings.db          # Created automatically when the application runs
└── README.md
```

## ⚙️ Backend Architecture

The Flask backend initializes a SQLite database named `bookings.db`.

The database contains a `bookings` table with:

- `id`
- `name`
- `email`
- `phone`
- `apartment`
- `start_date`
- `duration`

The database is initialized automatically when `app.py` starts.

## 🔗 API Endpoints

### `GET /`

Loads the main KhanLiving website.

### `POST /book`

Receives booking information in JSON format and stores the booking in the SQLite database.

Example request:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "+91XXXXXXXXXX",
  "apartment": "Chic Downtown Loft",
  "start_date": "2026-08-15",
  "duration": 3
}
```

Successful response:

```json
{
  "message": "Booking successful!"
}
```

### `POST /contact`

Receives contact form information.

Example request:

```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "message": "I would like more information about the apartments."
}
```

Successful response:

```json
{
  "message": "Message sent successfully!"
}
```

## 🚀 Installation & Setup

### 1. Clone or download the project

Place all project files in the same project directory.

### 2. Install Python

Make sure Python is installed on your system.

Check the installation:

```bash
python --version
```

### 3. Install Flask

```bash
pip install flask
```

### 4. Run the Flask application

```bash
python app.py
```

The Flask development server will start locally.

### 5. Open the application

Open the local server address shown in the terminal, typically:

```text
http://127.0.0.1:5000
```

The SQLite database `bookings.db` is created automatically when the application starts.

## 🧩 How the System Works

```text
User
  │
  ▼
KhanLiving Frontend
  │
  ├── Browse Apartments
  ├── Filter / Sort
  ├── Select Apartment
  ├── Submit Booking
  └── Send Contact Message
  │
  ▼
JavaScript Fetch API
  │
  ▼
Flask Backend
  │
  ├── /book
  └── /contact
  │
  ▼
SQLite Database
  │
  └── bookings.db
```

## 👤 User Benefits

The system provides users with:

- A simple apartment discovery interface.
- Faster property filtering and comparison.
- Monthly rental information in one place.
- Easy online booking requests.
- Automatic estimated rental cost calculation.
- Mobile-friendly access.
- Convenient online contact functionality.

## 📊 Current Apartment Data

The current JavaScript dataset contains six apartments, including:

| Apartment | Location | Price / Month | Beds | Rating |
|---|---|---:|---:|---:|
| Chic Downtown Loft | Downtown Core | ₹2200 | 1 | 4.8 |
| Riverside Serenity Suite | Riverside District | ₹1850 | 2 | 4.5 |
| Parkview Family Home | Parkside Suburb | ₹2900 | 3 | 4.2 |
| Studio Sparkle | Downtown Core | ₹1450 | Studio | 4.0 |
| Uptown Modern Flat | Uptown Views | ₹2600 | 2 | 4.7 |
| Cozy Garden Studio | Parkside Suburb | ₹1350 | 1 | 4.3 |

## 🔐 Data Storage

Booking information is stored locally in SQLite using parameterized SQL queries.

The database is intended for the project's booking functionality and is automatically initialized by the Flask application.

## ⚠️ Current Project Notes

This README describes the implementation present in the uploaded project files.

A few implementation details should be considered during further development:

- Apartment data is currently stored in `script.js`, rather than being retrieved from a backend database.
- Contact messages are printed by the Flask backend and are not persisted in a database.
- The Flask application currently runs with `debug=True`, which is suitable for development but should be changed for production deployment.
- External image URLs and CDN resources are used by the frontend.
- Some displayed location/filter values and apartment dataset locations are not fully aligned, so the filter data can be standardized in a future version.
- The project currently has no authentication or admin dashboard.

## 🔮 Future Enhancements

Possible future improvements include:

- User registration and login.
- Admin dashboard.
- Apartment management system.
- Add, update, and delete apartment listings.
- Store contact messages in the database.
- Booking status management.
- Online payment integration.
- Real-time apartment availability.
- Advanced location-based search.
- Google Maps integration.
- Email/SMS booking confirmation.
- Production database such as MySQL or PostgreSQL.
- Secure authentication and authorization.
- Deployment to a cloud platform.

## 👨‍💻 Project Skills Demonstrated

This project demonstrates practical skills in:

- Full-stack web development
- Python and Flask
- REST API development
- SQLite database integration
- JavaScript DOM manipulation
- JavaScript event handling
- Fetch API and asynchronous programming
- Client-side filtering and sorting
- Form validation and submission
- Responsive web design
- Tailwind CSS
- UI/UX implementation

## 📄 License

This project is intended for educational and project-development purposes. Add an appropriate open-source license if the project is distributed publicly.

---

### Project Summary

**KhanLiving is a full-stack apartment and PG monthly rental booking application that combines a responsive JavaScript frontend with a Flask and SQLite backend to simplify apartment discovery, filtering, booking requests, cost estimation, and customer communication.**
