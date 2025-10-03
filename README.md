# 📊 Feedback Analytics Platform

A comprehensive feedback management and analytics platform built with **FastAPI** backend and **Streamlit** frontend, featuring AI-powered insights and interactive visualizations.

## 🚀 Features

- **User Authentication** - Secure login/register system
- **Feedback Management** - Submit and view customer feedback
- **AI-Powered Analytics** - Intelligent insights using Google Gemini AI
- **Interactive Dashboards** - Beautiful Streamlit frontend
- **CSV Analysis** - Upload and analyze feedback data with charts
- **Real-time Visualizations** - Plotly charts and graphs
- **MySQL Database** - Robust data storage
- **RESTful API** - FastAPI backend with automatic documentation

## 🏗️ Architecture

```
├── app/
│   ├── controllers/          # API endpoints
│   ├── services/            # Business logic
│   ├── dao/                 # Data access layer
│   ├── models/              # Pydantic models
│   ├── config/              # Database configuration
│   └── utils/               # Utility functions
├── static/                  # Static web files
├── logs/                    # Application logs
├── main.py                  # FastAPI application
├── streamlit_app.py         # Streamlit frontend
├── run_apps.py              # Launch script
└── requirements.txt         # Dependencies
```

## 📋 Prerequisites

- **Python 3.8+**
- **MySQL Server** (local or remote)
- **Google Gemini API Key** (for AI analysis)

## ⚙️ Setup and Installation

### 1. Clone the Repository
```bash
git clone <repository-url>
cd FASTAPI-master
```

### 2. Create Virtual Environment
```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Database Setup
```bash
# Run the database setup script
python setup_database.py
```

### 5. Environment Configuration
Create a `.env` file in the root directory:
```env
# Database Configuration
DB_HOST=localhost
DB_NAME=feedback_db
DB_USER=root
DB_PASSWORD=your_mysql_password
DB_PORT=3306

# Google AI Configuration
GOOGLE_API_KEY=your_gemini_api_key
```

## 🚀 Running the Application

### Option 1: Run Both Apps Together (Recommended)
```bash
python run_apps.py
```
This will start both FastAPI backend and Streamlit frontend automatically.

### Option 2: Run Separately

**Terminal 1 - FastAPI Backend:**
```bash
python -m uvicorn main:app --reload
```

**Terminal 2 - Streamlit Frontend:**
```bash
python -m streamlit run streamlit_app.py
```

## 🌐 Access URLs

- **Streamlit Frontend**: http://localhost:8501
- **FastAPI Backend**: http://127.0.0.1:8000
- **API Documentation**: http://127.0.0.1:8000/docs
- **Alternative API Docs**: http://127.0.0.1:8000/redoc

## 📱 Application Features

### 🔐 Authentication
- User registration and login
- Secure password hashing
- Session management

### 📝 Feedback Management
- Submit new feedback
- View all feedback entries
- Search and filter functionality

### 📊 Analytics Dashboard
- Upload CSV files for analysis
- AI-powered insights and recommendations
- Interactive charts and visualizations
- Business intelligence reports

### 📈 Visualizations
- Customer satisfaction analysis
- Feedback trends over time
- Issue categorization
- Sentiment analysis
- Rating distributions

## 🛠️ API Endpoints

### Authentication
- `POST /api/users/register` - Register new user
- `POST /api/users/login` - User login
- `GET /api/users/` - Get all users
- `GET /api/users/{user_id}` - Get user by ID

### Feedback
- `POST /api/feedback/` - Submit feedback
- `GET /api/feedback/` - Get all feedback

### Analytics
- `POST /api/analyze-feedback/` - Analyze CSV (JSON response)
- `POST /api/analyze-feedback-html/` - Analyze CSV (HTML response)

## 🔧 Configuration

### Database Configuration
Update `.env` file with your MySQL credentials:
```env
DB_HOST=your_host
DB_NAME=feedback_db
DB_USER=your_username
DB_PASSWORD=your_password
DB_PORT=3306
```

### AI Configuration
Get your Google Gemini API key from [Google AI Studio](https://makersuite.google.com/app/apikey) and add to `.env`:
```env
GOOGLE_API_KEY=your_api_key_here
```

## 📊 Sample Data Format

For CSV analysis, use this format:
```csv
name,email,message,rating,date
John Doe,john@example.com,Great service!,5,2024-01-01
Jane Smith,jane@example.com,Needs improvement,3,2024-01-02
```

## 🐛 Troubleshooting

### Common Issues

1. **Database Connection Error**
   - Ensure MySQL is running
   - Check credentials in `.env` file
   - Run `python setup_database.py`

2. **Import Errors**
   - Activate virtual environment
   - Install dependencies: `pip install -r requirements.txt`

3. **Port Already in Use**
   - Change ports in `run_apps.py`
   - Kill existing processes

4. **AI Analysis Not Working**
   - Verify Google API key in `.env`
   - Check internet connection

## 📝 Development

### Adding New Features
1. **Backend**: Add controllers in `app/controllers/`
2. **Frontend**: Update `streamlit_app.py`
3. **Database**: Modify `app/config/database.py`

### Testing
```bash
# Test FastAPI endpoints
curl -X GET "http://127.0.0.1:8000/health"

# Test Streamlit
streamlit run streamlit_app.py
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -am 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

This project is licensed under the MIT License.

## ©️ Copyright

© 2025 Advay Suryavanshi. All rights reserved.

This software and associated documentation files (the "Software") are the intellectual property of Advay Suryavanshi. Unauthorized copying, modification, distribution, or use of this software is strictly prohibited without explicit written permission from the copyright holder.

## 🆘 Support

For issues and questions:
1. Check the troubleshooting section
2. Review API documentation at `/docs`
3. Create an issue on GitHub

---

**Happy Analyzing! 📊✨**

*Copyright © 2025 Advay Suryavanshi. All rights reserved.*