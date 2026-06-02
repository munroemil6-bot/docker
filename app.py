# This Flask application serves motivational and inspirational quotes.

from flask import Flask, render_template, jsonify
from datetime import datetime

# Initialize Flask application
# Flask handles HTTP requests and serves web pages and API endpoints
app = Flask(__name__)

# QUOTES DATABASE
# In a real application, this would be stored in a database like PostgreSQL
QUOTES_DB = {
    'motivational': [
        {'id': 1, 'text': 'The only way to do great work is to love what you do.'},
        {'id': 2, 'text': 'Believe you can and you\'re halfway there.'},
        {'id': 3, 'text': 'Success is not final, failure is not fatal.'},
        {'id': 4, 'text': 'It is during our darkest moments that we must focus to see the light.'},
        {'id': 5, 'text': 'The future belongs to those who believe in the beauty of their dreams.'},
    ],
    'success': [
        {'id': 6, 'text': 'Don\'t watch the clock; do what it does. Keep going.'},
        {'id': 7, 'text': 'Success is the sum of small efforts repeated day in and day out.'},
        {'id': 8, 'text': 'Your limitation—it\'s only your imagination.'},
        {'id': 9, 'text': 'Push yourself, because no one else is going to do it for you.'},
    ],
    'perseverance': [
        {'id': 10, 'text': 'Fall seven times, stand up eight.'},
        {'id': 11, 'text': 'It does not matter how slowly you go as long as you do not stop.'},
        {'id': 12, 'text': 'Everything you want is on the other side of fear.'},
    ],
    'wisdom': [
        {'id': 13, 'text': 'The only true wisdom is in knowing you know nothing.'},
        {'id': 14, 'text': 'Knowledge speaks, but wisdom listens.'},
        {'id': 15, 'text': 'In the middle of difficulty lies opportunity.'},
    ],
}

# Route 1: Home Page
@app.route('/')
def home():
    """
    Serve the home page (index.html).
    The HTML template contains the UI for browsing quotes.
    """
    return render_template('index.html')

# Route 2: Get All Quotes
@app.route('/api/quotes')
def get_all_quotes():
    """
    API endpoint that returns all quotes from all categories.
    """
    all_quotes = []
    for category, quotes in QUOTES_DB.items():
        for quote in quotes:
            quote_with_category = dict(quote)
            quote_with_category['category'] = category
            all_quotes.append(quote_with_category)

    return jsonify({
        'total': len(all_quotes),
        'quotes': all_quotes
    })

# Route 3: Get Quotes by Category
@app.route('/api/quotes/category/<category>')
def get_quotes_by_category(category):
    """
    API endpoint to get quotes for a specific category.
    Example: /api/quotes/category/motivational
    """
    category = category.lower()

    if category not in QUOTES_DB:
        return jsonify({
            'error': f'Category "{category}" not found',
            'available_categories': list(QUOTES_DB.keys())
        }), 404

    quotes = [dict(quote, category=category) for quote in QUOTES_DB[category]]
    return jsonify({
        'category': category,
        'total': len(quotes),
        'quotes': quotes
    })

# Route 4: Get All Categories
@app.route('/api/categories')
def get_categories():
    """
    API endpoint that returns all available quote categories.
    """
    categories = []
    for category_name, quotes in QUOTES_DB.items():
        categories.append({
            'name': category_name,
            'count': len(quotes)
        })

    return jsonify({
        'categories': categories,
        'total_categories': len(categories)
    })

# Route 5: App Info
@app.route('/api/info')
def app_info():
    """
    API endpoint that returns information about the application.
    """
    return jsonify({
        'app': 'Quotes Application',
        'version': '1.0.0',
        'description': 'Browse inspirational quotes and categories',
        'environment': 'Docker Container',
        'timestamp': datetime.now().isoformat(),
        'total_quotes': sum(len(quotes) for quotes in QUOTES_DB.values()),
        'categories': list(QUOTES_DB.keys()),
    })

# Main Entry Point
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
