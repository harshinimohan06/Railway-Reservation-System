# 🚂 Railway Reservation System - Full Stack Project

A complete, production-ready railway booking system with AI-powered features, real-time train details, and admin management.

## 📋 Project Structure

```
RailwayReservation1/
├── app.py                          # Main landing page with hero section & stats
├── database.py                     # Database operations & core functions
├── pages/
│   ├── Login.py                   # User authentication (login/signup)
│   ├── Reservation.py             # Book trains with search & booking form
│   ├── Train_Details.py           # View detailed train info & reviews
│   ├── PNR_STATUS.py              # Track booking status by PNR
│   ├── Cancellation.py            # Cancel active bookings
│   ├── AI_Assistant.py            # AI-powered booking assistant
│   ├── Smartroutes.py             # AI route optimization
│   ├── DelayAlerts.py             # Real-time train delay alerts
│   ├── Entertainment.py           # Onboard entertainment guide
│   ├── Feedback.py                # User feedback & ratings
│   ├── Contact.py                 # Contact information
│   ├── About.py                   # Project information
│   └── Management.py              # Admin dashboard
├── railway.db                     # SQLite database
└── requirements.txt               # Python dependencies

```

## ✨ Key Features

### 🎯 User Features
- **🔐 Authentication**: Secure login/signup system
- **🔍 Train Search**: Search trains by route, date, and filters
- **🚆 Train Details**: View comprehensive train information with reviews
- **🎫 Booking System**: Easy seat selection and reservation
- **📋 PNR Tracking**: Track booking status in real-time
- **🗑️ Cancellation**: Cancel bookings with instant refunds
- **⭐ Reviews**: Read and write train reviews with ratings
- **🧠 Smart Routes**: AI-powered route optimization (fastest/cheapest)
- **🚨 Delay Alerts**: Real-time train delay notifications
- **🎬 Entertainment**: Onboard entertainment recommendations
- **💬 AI Assistant**: Chat with AI for booking help
- **📝 Feedback**: Submit feedback and ratings

### 👑 Admin Features
- **📊 Dashboard**: System statistics and metrics
- **🚆 Train Management**: View and manage train information
- **👥 User Management**: Monitor registered users
- **🎫 Booking Management**: Track and manage all bookings
- **📈 Reports**: Generate system reports
- **⚙️ System Settings**: Configure system parameters

## 🗄️ Database Schema

### Users Table
```sql
- user_id (PRIMARY KEY)
- username (UNIQUE)
- email (UNIQUE)
- password_hash
- phone
```

### Trains Table
```sql
- train_id (PRIMARY KEY)
- train_no (UNIQUE)
- name
- from_station
- to_station
- total_seats
- ac_seats
- price
- duration
- class_type
```

### Bookings Table
```sql
- booking_id (PRIMARY KEY)
- user_id (FOREIGN KEY)
- train_id (FOREIGN KEY)
- seat_number
- pnr (UNIQUE)
- journey_date
- booking_date
- status
```

### Reviews Table
```sql
- review_id (PRIMARY KEY)
- user_id (FOREIGN KEY)
- train_id (FOREIGN KEY)
- rating
- review_text
- review_date
```

## 🎨 UI/UX Design

### Modern Dark Theme
- **Background**: Gradient from #0a0a0a to #1a1a2e
- **Primary Accent**: #ffc107 (Yellow/Gold)
- **Secondary Colors**: 
  - Success: #4caf50 (Green)
  - Info: #2196f3 (Blue)
  - Warning: #ff9800 (Orange)
  - Danger: #f44336 (Red)

### Components
- Glassmorphism cards with transparency
- Smooth animations and transitions
- Responsive grid layouts
- Custom styled inputs and buttons
- Enhanced form validation

## 🔧 Technology Stack

### Backend
- **Framework**: Streamlit
- **Language**: Python 3.x
- **Database**: SQLite3
- **Authentication**: SHA-256 password hashing

### Frontend
- **Framework**: Streamlit UI Components
- **Styling**: Custom CSS/HTML
- **Charts**: Built-in Streamlit metrics
- **Forms**: Streamlit form components

### AI Integration
- **AI Model**: Google's Gemini 2.5 Flash
- **Features**: Smart recommendations, route optimization

## 🚀 Installation & Setup

### Prerequisites
- Python 3.8+
- pip package manager

### Installation Steps

1. **Clone/Setup the project**
```bash
cd RailwayReservation1
```

2. **Install dependencies**
```bash
pip install streamlit google-generativeai sqlite3 pandas hashlib
```

3. **Run the application**
```bash
streamlit run app.py
```

4. **Access the app**
```
Open browser to: http://localhost:8501
```

## 👤 Demo Credentials

### Admin Account
- **Email**: harshini@test.com
- **Password**: 123456
- **Access**: Full admin panel

### Test User
- Create new account with any email and password

## 🎮 Usage Guide

### For Users
1. **Login/Signup**: Create an account or login
2. **Search Trains**: Use Reservation page to search
3. **View Details**: Click train for detailed information
4. **Book Ticket**: Select seat and confirm booking
5. **Track PNR**: Check status in PNR Status page
6. **Read Reviews**: Check passenger experiences

### For Admin
1. **Login**: Use admin credentials
2. **Dashboard**: View system statistics
3. **Manage Trains**: Add/edit train information
4. **Monitor Users**: Track registered users
5. **Track Bookings**: Monitor all reservations
6. **Generate Reports**: Create system reports

## 📊 Sample Train Data

Pre-loaded 7 trains:
- **12601**: Chennai Mail (MAS-SBC) - ₹850, 6h30m
- **12030**: Shatabdi Express (MAS-SBC) - ₹1200, 5h45m
- **12605**: Palakkad SF Express (MAS-PGT) - ₹720, 11h20m
- **12609**: Mysuru Express (MAS-MYS) - ₹650, 8h15m
- **22160**: Mumbai CSMT SF (MAS-CSMT) - ₹1500, 22h30m
- **12657**: MGR Chennai Central (MAS-AND) - ₹950, 13h45m
- **22625**: Kerala SF Express (MAS-ERS) - ₹1100, 15h20m

## 🔐 Security Features

- **Password Hashing**: SHA-256 encryption
- **Session Management**: Streamlit session state
- **Admin Authentication**: Role-based access control
- **Data Validation**: Input sanitization
- **SQL Injection Prevention**: Parameterized queries

## 📱 Responsive Design

- **Desktop**: Full-width layouts with multi-column grids
- **Tablet**: Adapted layouts with 2-column grids
- **Mobile**: Single-column responsive design

## 🎯 Future Enhancements

- [ ] Payment gateway integration
- [ ] Email notifications
- [ ] SMS alerts
- [ ] Mobile app (Flutter/React Native)
- [ ] Advanced analytics dashboard
- [ ] Multi-language support
- [ ] Dark/Light theme toggle
- [ ] User profile customization
- [ ] Group booking discounts
- [ ] Loyalty rewards program

## 🐛 Troubleshooting

### Issue: Database not found
**Solution**: Delete `railway.db` and restart app - it will recreate

### Issue: Streamlit not responding
**Solution**: Clear cache with `Ctrl+C` and restart

### Issue: AI Assistant not working
**Solution**: Check Google API key in `app.py` and `AI_Assistant.py`

## 📝 Notes

- **Demo Data**: System includes 7 pre-loaded trains
- **Auto-initialization**: Database tables created automatically on first run
- **Admin User**: harshini@test.com with password 123456
- **File Size**: Keep database < 100MB for optimal performance

## 📞 Support

For issues or feature requests:
1. Check the Train_Details.py page for viewing information
2. Use Management.py for admin functionalities
3. Refer to the About.py page for project information

## 📄 License

This is a demonstration project for educational purposes.

## 👨‍💻 Author

**Built by**: Harshini Mohan & Harini R

---

**Last Updated**: June 11, 2026
**Version**: 2.0 - Full Stack Release
