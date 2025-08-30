# Travela Backend API

A FastAPI-based backend for the Travela travel booking application, providing authentication, user management, bookings, favorites, and search functionality.

## Features

- **Authentication**: JWT-based authentication with user registration and login
- **User Management**: Profile updates, password changes, and profile image uploads
- **Bookings**: Create, read, update, and delete travel bookings
- **Favorites**: Save and manage favorite hotels/destinations
- **Search History**: Track and manage search queries
- **File Uploads**: Profile image upload with static file serving

## Tech Stack

- **FastAPI**: Modern, fast web framework for building APIs
- **SQLAlchemy**: SQL toolkit and ORM
- **SQLite**: Lightweight database (configurable for production)
- **JWT**: JSON Web Tokens for authentication
- **Pydantic**: Data validation using Python type annotations
- **Uvicorn**: ASGI server for running the application

## Installation

1. **Clone the repository**

   ```bash
   git clone <repository-url>
   cd backend
   ```

2. **Create a virtual environment**

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables** (optional)
   Create a `.env` file in the root directory:

   ```env
   DATABASE_URL=sqlite:///./travela.db
   SECRET_KEY=your-secret-key-here
   ACCESS_TOKEN_EXPIRE_MINUTES=60
   JWT_ALGORITHM=HS256
   MEDIA_ROOT=./media
   ENV=development
   ```

5. **Run the application**
   ```bash
   uvicorn app.main:app --reload
   ```

The API will be available at `http://localhost:8000`

## API Documentation

Once the server is running, you can access:

- **Interactive API docs**: `http://localhost:8000/docs`
- **ReDoc documentation**: `http://localhost:8000/redoc`

## API Endpoints

### Authentication (`/auth`)

- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get access token
- `POST /auth/refresh` - Refresh access token

### Users (`/users`)

- `GET /users/me` - Get current user profile
- `PUT /users/me/update` - Update user profile
- `POST /users/me/upload-profile-image` - Upload profile image

### Bookings (`/bookings`)

- `POST /bookings/` - Create a new booking
- `GET /bookings/` - List user's bookings
- `PUT /bookings/{booking_id}` - Update a booking
- `DELETE /bookings/{booking_id}` - Delete a booking

### Favorites (`/favorites`)

- `POST /favorites/` - Add a hotel to favorites
- `GET /favorites/` - List user's favorites
- `DELETE /favorites/{favorite_id}` - Remove from favorites

### Searches (`/searches`)

- `POST /searches/` - Save a search query
- `GET /searches/` - List user's search history
- `DELETE /searches/clear` - Clear all search history

## Database Schema

The application uses SQLAlchemy ORM with the following main models:

- **User**: User accounts with authentication
- **Booking**: Travel bookings with guest information
- **Favorite**: Saved hotels/destinations
- **Search**: Search query history

## File Structure

```
app/
├── auth/           # Authentication routes, models, schemas
├── bookings/       # Booking management
├── core/           # Configuration and security utilities
├── database.py     # Database connection and session
├── favorites/      # Favorites management
├── main.py         # FastAPI application setup
├── searches/       # Search history management
└── users/          # User profile management
```

## Development

### Running in Development Mode

```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

### Database Migrations

The application uses SQLAlchemy's `create_all()` for simplicity. For production, consider using Alembic for database migrations.

### Testing

Add tests to a `tests/` directory and run with pytest:

```bash
pip install pytest
pytest
```

## Production Deployment

1. **Set environment variables** for production:

   ```env
   ENV=production
   DATABASE_URL=postgresql://user:password@localhost/travela
   SECRET_KEY=your-secure-secret-key
   ```

2. **Use a production ASGI server** like Gunicorn:

   ```bash
   pip install gunicorn
   gunicorn app.main:app -w 4 -k uvicorn.workers.UvicornWorker
   ```

3. **Set up a reverse proxy** (nginx) for static file serving and SSL termination

## Security Considerations

- Change the default `SECRET_KEY` in production
- Use HTTPS in production
- Implement rate limiting for API endpoints
- Add input validation and sanitization
- Consider using environment-specific database URLs
- Implement proper CORS policies for your frontend domain

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests if applicable
5. Submit a pull request

## License

[Add your license information here]

