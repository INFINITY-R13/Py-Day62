# Coffee & Wifi Finder

A Flask web application that helps you find cafes with reliable wifi, power outlets, and great coffee. Perfect for remote workers and digital nomads looking for the ideal workspace.

## Features

- **Browse Cafes**: View a comprehensive list of cafes with detailed ratings
- **Add New Cafes**: Contribute to the database by adding new cafe information
- **Rating System**: Rate cafes on coffee quality, wifi strength, and power socket availability
- **Responsive Design**: Clean, mobile-friendly interface with Bootstrap styling
- **Interactive Links**: Direct links to Google Maps locations

## Tech Stack

- **Backend**: Flask (Python)
- **Frontend**: HTML5, Bootstrap 5, CSS3
- **Forms**: Flask-WTF with WTForms validation
- **Data Storage**: CSV file format
- **Styling**: Custom CSS with dark theme

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd coffee-and-wifi
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Run the application:
```bash
python main.py
```

4. Open your browser and navigate to `http://localhost:5002`

## Usage

### Viewing Cafes
- Visit the home page and click "Show Me!" to see all cafes
- Each cafe displays ratings for coffee, wifi, and power availability
- Click on "Maps Link" to view the location on Google Maps

### Adding a Cafe
- Navigate to the "Add Cafe" page
- Fill out the form with:
  - Cafe name
  - Google Maps URL
  - Opening and closing times
  - Ratings for coffee, wifi, and power (1-5 stars or none)
- Submit to add the cafe to the database

## Project Structure

```
coffee-and-wifi/
├── main.py                 # Flask application and routes
├── requirements.txt        # Python dependencies
├── cafe-data.csv          # Cafe database (tab-separated)
├── README.md              # Project documentation
├── static/
│   └── css/
│       └── styles.css     # Custom styling
└── templates/
    ├── base.html          # Base template
    ├── index.html         # Home page
    ├── add.html           # Add cafe form
    └── cafes.html         # Cafe listing page
```

## Rating System

- **Coffee**: 1-5 stars rating system
- **Wifi**: None, 1-5 stars (strength and reliability)
- **Power**: None, 1-5 stars (socket availability)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test the application
5. Submit a pull request

## Development Notes

- The application uses tab-separated CSV format for data storage
- Form validation ensures all required fields are completed
- Bootstrap 5 provides responsive design components
- Custom CSS creates a dark theme for better user experience

## License

This project is part of a Python learning exercise (Day 62).
