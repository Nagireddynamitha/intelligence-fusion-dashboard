# 🌍 Intelligence Fusion Dashboard

## 📌 About the Project

This project is a web-based dashboard that brings together different types of intelligence data and displays them on an interactive map. The goal is to make it easy to understand and analyze information from multiple sources in one place.

Instead of looking at raw data, users can visually explore intelligence points on a map and quickly get insights through simple interactions like hovering or clicking.

---

## 🎯 Objective

The main aim of this project is to:

* Collect data from multiple sources
* Allow users to upload their own data
* Display everything clearly on a map
* Provide quick insights through visualization

---

## 🧰 Technologies Used

### Frontend

* HTML – for structuring the webpage
* CSS – for styling and modern UI design
* JavaScript – for handling logic and interactions

### Libraries

* Leaflet.js – for map visualization
* Chart.js – for displaying data in chart format

### Backend

* Flask (Python) – for handling APIs and data processing

### Data Formats

* JSON – used as the primary data format
* CSV – used for manual data upload

---

## ✨ Features

### 📍 Interactive Map

* Displays intelligence points as markers
* Each marker represents a specific type of data

### 🔍 Data Types

* OSINT – open-source information
* HUMINT – human-based reports
* IMINT – image-based intelligence

### 📊 Analytics

* Shows total data count
* Displays category-wise distribution using a chart

### 📂 Data Upload

* Users can upload CSV files
* Uploaded data is automatically processed and displayed

### 🖱️ User Interaction

* Hover over markers to view details
* Click on the map to add new data points

### 🎨 UI Enhancements

* Clean and modern design
* Dark mode support
* Smooth user experience

---

## 🔄 How It Works

1. The frontend requests data from the backend
2. The backend sends data in JSON format
3. The map displays the data as markers
4. Charts and statistics update automatically
5. Users can upload or add new data, which updates the dashboard in real time

---

## ▶️ How to Run the Project

1. Install required libraries:

   ```bash
   pip install flask
   ```

2. Run the application:

   ```bash
   python app.py
   ```

3. Open your browser and go to:

   ```
   http://127.0.0.1:5000/
   ```

---

## 🚀 Future Improvements

* Connect to a real database like MongoDB
* Add real-time data updates
* Improve map visualization with clustering
* Deploy the project online

---

## 📌 Conclusion

This project demonstrates how different technologies can be combined to build an interactive and useful dashboard. It focuses on making data easy to understand through visualization and user-friendly design.

---
