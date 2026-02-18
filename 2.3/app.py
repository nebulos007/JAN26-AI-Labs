import os
from flask import Flask, request, g, jsonify
import sqlite3


app = Flask(__name__)
# Use absolute path instead of relative path
app.config['DATABASE'] = os.path.join(os.path.dirname(__file__), 'users.db')


def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(app.config['DATABASE'])
    return g.db


@app.teardown_appcontext
def close_connection(exception):
    """Close database connection after each request"""
    db = getattr(g, 'db', None)
    if db is not None:
        db.close()


@app.route('/user')
def get_user_profile():
    # Input validation
    user_id = request.args.get('id', '').strip()
    if not user_id:
        return jsonify({'error': 'Missing or invalid user_id parameter'}), 400
    
    # Validate that user_id is numeric to prevent injection
    if not user_id.isdigit():
        return jsonify({'error': 'user_id must be a number'}), 400
    
    try:
        db = get_db()
        cursor = db.cursor()
        
        # Use parameterized query to prevent SQL injection
        query = "SELECT user_id, username, email FROM users WHERE user_id = ?"
        cursor.execute(query, (user_id,))
        
        user_data = cursor.fetchone()
        
        # Handle case where user is not found
        if user_data is None:
            return jsonify({'error': 'User not found'}), 404
        
        temp = process_data(user_data)
        res = format_response(temp)
        
        return res
    
    except sqlite3.DatabaseError as e:
        # Log actual error but return generic message to client
        print(f"Database error: {e}")
        return jsonify({'error': 'Database error occurred'}), 500
    except Exception as e:
        print(f"Unexpected error: {e}")
        return jsonify({'error': 'An unexpected error occurred'}), 500


def process_data(user_data):
    """Transform raw database tuple into processed format."""
    if not user_data:
        return None
    # Replace with your actual data processing logic
    user_id, username, email = user_data
    return {
        'id': user_id,
        'username': username,
        'email': email
    }


def format_response(user_profile):
    """Format processed user data for JSON response."""
    if not user_profile:
        return jsonify({'error': 'No user data available'}), 404
    return jsonify({'data': user_profile}), 200
