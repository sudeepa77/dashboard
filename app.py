from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_wtf.csrf import CSRFProtect
from uuid import uuid4
from supabase import create_client, Client
import os
from config import Config

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)
app.secret_key = app.config['SECRET_KEY']

# Initialize CSRF protection
csrf = CSRFProtect(app)

# Initialize Supabase client
supabase: Client = create_client(Config.SUPABASE_URL, Config.SUPABASE_KEY)

# Function to fetch posts
def fetch_posts():
    try:
        resources_response = supabase.table('resources').select("*").execute()
        resources = resources_response.data or []

        posts = []
        for resource in resources:
            status_response = supabase.table('status_updates').select("*").eq('resource_id', resource['id']).order('created_at', desc=True).limit(1).execute()
            status = status_response.data[0] if status_response.data else None

            upvotes_response = supabase.table('upvotes').select('id', count='exact').eq('resource_id', resource['id']).execute()
            upvotes_count = upvotes_response.count if hasattr(upvotes_response, 'count') else len(upvotes_response.data)

            post = {
                'id': resource['id'],
                'title': resource['name'],
                'image_url': resource['image_url'],
                'description': status['status_message'] if status else '',
                'upvotes': upvotes_count,
                'comments': 0,
                'crowd': status['crowd_level'] if status else '',
                'chips': status['chips_available'] if status else '',
                'queue': status['queue_length'] if status else ''
            }
            posts.append(post)
        posts.sort(key=lambda x: x['upvotes'], reverse=True)
        return posts
    except Exception as e:
        print(f"Error fetching posts: {e}")
        return []

# Route for the homepage
@app.route('/')
def index():
    posts = fetch_posts()
    return render_template('index.html', posts=posts)

# Route for the about page
@app.route('/about')
def about():
    return render_template('about.html')

# Route for the profile page
@app.route('/profile')
def profile():
    if 'username' not in session:
        return redirect(url_for('login'))
    return render_template('profile.html', username=session['username'])

# Route for the admin page
@app.route('/admin')
def admin():
    if not session.get('is_admin'):
        return redirect(url_for('index'))
    return render_template('admin.html')

# Route for logging out
@app.route('/logout')
def logout():
    session.pop('username', None)
    session.pop('is_admin', None)
    return redirect(url_for('index'))

# Route for updating a post
@app.route('/update_post/<post_id>', methods=['POST'])
def update_post(post_id):
    if 'username' not in session:
        return redirect(url_for('login'))

    description = request.form['description']
    crowd = request.form['crowd']
    chips = request.form['chips']
    queue = request.form['queue']

    # Check if a status update exists for the resource
    status_response = supabase.table('status_updates').select("*").eq('resource_id', post_id).execute()
    status = status_response.data

    if status:
        # Update the existing status update
        supabase.table('status_updates').update({
            'crowd_level': crowd,
            'chips_available': chips,
            'queue_length': queue,
            'status_message': description
        }).eq('resource_id', post_id).execute()
    else:
        # Create a new status update
        supabase.table('status_updates').insert({
            'id': str(uuid4()),
            'resource_id': post_id,
            'crowd_level': crowd,
            'chips_available': chips,
            'queue_length': queue,
            'status_message': description
        }).execute()

    return redirect(url_for('index'))

# Route for creating a post
@app.route('/create_post', methods=['GET', 'POST'])
def create_post():
    if 'username' not in session:
        return redirect(url_for('login'))

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        crowd = request.form['crowd']
        chips = request.form['chips']
        queue = request.form['queue']

        # Insert new resource
        resource_data = {
            'id': str(uuid4()),
            'name': title,
        }
        supabase.table('resources').insert(resource_data).execute()

        # Insert initial status update
        status_data = {
            'id': str(uuid4()),
            'resource_id': resource_data['id'],
            'status_message': description,
            'crowd_level': crowd,
            'chips_available': chips,
            'queue_length': queue,
        }
        supabase.table('status_updates').insert(status_data).execute()

        return redirect(url_for('index'))
    return render_template('create_post.html')

# Run the app
if __name__ == '__main__':
    debug_mode = os.getenv('FLASK_DEBUG', 'False').lower() == 'true'
    app.run(debug=debug_mode)