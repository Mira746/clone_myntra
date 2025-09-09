from flask import Flask, render_template, request, redirect, url_for, session, jsonify, flash
from db import Database
import os
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'myntra_secret_key_2024'
app.config['SESSION_TYPE'] = 'filesystem'

# Initialize database
db = Database()

# Demo data bootstrap: hash plaintext passwords and attach real product images if missing
def bootstrap_demo_data():
    try:
        # 1) Hash any plaintext user passwords (no $2 prefix)
        users = db.execute_query("SELECT user_id, password FROM User")
        for u in users:
            pwd = u.get('password')
            if pwd and not (pwd.startswith('$2a$') or pwd.startswith('$2b$') or pwd.startswith('$2y$')):
                # hash and update
                hashed = db.hash_password(pwd)
                db.execute_update("UPDATE User SET password = %s WHERE user_id = %s", (hashed, u['user_id']))

        # 2) Ensure product images are valid URLs
        products = db.execute_query("SELECT product_id, name, category, image_url FROM Product")
        fallback_by_category = {
            'Clothing': 'https://images.unsplash.com/photo-1520975922325-24f81fc8f6b0?w=800&auto=format&fit=crop&q=60',
            'Footwear': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop&q=60',
            'Accessories': 'https://images.unsplash.com/photo-1512427691650-1f0b88f1a54f?w=800&auto=format&fit=crop&q=60',
            'Electronics': 'https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?w=800&auto=format&fit=crop&q=60'
        }
        specific_by_name = {
            'Casual T-Shirt': 'https://images.unsplash.com/photo-1520975922325-24f81fc8f6b0?w=800&auto=format&fit=crop&q=60',
            'Formal Shirt': 'https://images.unsplash.com/photo-1520974735194-6c0b5d98ba37?w=800&auto=format&fit=crop&q=60',
            'Denim Jeans': 'https://images.unsplash.com/photo-1514995428455-447d4443fa7f?w=800&auto=format&fit=crop&q=60',
            'Summer Dress': 'https://images.unsplash.com/photo-1520975594087-5794c1d4a6d6?w=800&auto=format&fit=crop&q=60',
            'Hoodie': 'https://images.unsplash.com/photo-1539533113208-f6df8cc8b543?w=800&auto=format&fit=crop&q=60',
            'Jacket': 'https://images.unsplash.com/photo-1495121553079-4c61bcce1892?w=800&auto=format&fit=crop&q=60',
            'Saree': 'https://images.unsplash.com/photo-1600607687920-4ce9cefc1f9f?w=800&auto=format&fit=crop&q=60',
            'Kurta Set': 'https://images.unsplash.com/photo-1620794345341-3e41b6c1f3d1?w=800&auto=format&fit=crop&q=60',
            'Sneakers': 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=800&auto=format&fit=crop&q=60',
            'Sandals': 'https://images.unsplash.com/photo-1618354691222-dfba7c772fb3?w=800&auto=format&fit=crop&q=60'
        }
        for p in products:
            image_url = p.get('image_url')
            needs_update = (not image_url) or image_url.startswith('img/') or image_url.startswith('./img')
            if needs_update:
                url = specific_by_name.get(p.get('name')) or fallback_by_category.get(p.get('category'))
                if url:
                    db.execute_update("UPDATE Product SET image_url = %s WHERE product_id = %s", (url, p['product_id']))
    except Exception as e:
        # Non-fatal for demo
        print(f"Bootstrap warning: {e}")

bootstrap_demo_data()

@app.route('/')
def index():
    """Homepage - redirect to login"""
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    """User and Admin login"""
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']
        user_type = request.form['user_type']
        
        if user_type == 'admin':
            admin = db.get_admin_by_email(email)
            if admin and admin['password'] == password:  # Simple check for demo
                session['admin_id'] = admin['admin_id']
                session['admin_name'] = admin['name']
                return redirect(url_for('admin_dashboard'))
            else:
                flash('Invalid admin credentials!', 'error')
        else:
            user = db.get_user_by_email(email)
            # Accept hashed or legacy plaintext for convenience
            def user_password_ok(input_pwd, stored_pwd):
                if not stored_pwd:
                    return False
                if stored_pwd.startswith(('$2a$', '$2b$', '$2y$')):
                    return db.verify_password(input_pwd, stored_pwd)
                return input_pwd == stored_pwd

            if user and user_password_ok(password, user['password']):
                session['user_id'] = user['user_id']
                session['user_name'] = user['name']
                return redirect(url_for('user_home'))
            else:
                flash('Invalid user credentials!', 'error')
    
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    """User registration"""
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        password = request.form['password']
        phone = request.form['phone']
        
        # Check if user already exists
        existing_user = db.get_user_by_email(email)
        if existing_user:
            flash('User with this email already exists!', 'error')
        else:
            if db.create_user(name, email, password, phone):
                flash('Registration successful! Please login.', 'success')
                return redirect(url_for('login'))
            else:
                flash('Registration failed! Please try again.', 'error')
    
    return render_template('register.html')

@app.route('/user_home')
def user_home():
    """User homepage with products"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    category = request.args.get('category')
    products = db.get_products_by_category(category)
    categories = db.get_categories()
    
    return render_template('user_home.html', 
                         products=products, 
                         categories=categories, 
                         selected_category=category)

@app.route('/admin_dashboard')
def admin_dashboard():
    """Admin dashboard with analytics"""
    if 'admin_id' not in session:
        return redirect(url_for('login'))
    
    return render_template('admin_dashboard.html')

@app.route('/api/analytics')
def get_analytics():
    """API endpoint for admin analytics data"""
    if 'admin_id' not in session:
        return jsonify({'error': 'Unauthorized'}), 401
    
    try:
        # 1. Category-wise product count
        category_count = db.execute_query("SELECT category, COUNT(*) AS total_products FROM Product GROUP BY category")
        
        # 2. Orders grouped by month with totals
        monthly_orders = db.execute_query("SELECT MONTH(order_date) AS month, SUM(total_amount) AS total_sales FROM `Order` GROUP BY MONTH(order_date)")
        
        # 3. Max product sold in a month
        max_product = db.execute_query("SELECT p.name, SUM(oi.quantity) AS total_sold, MONTH(o.order_date) AS month FROM OrderItem oi JOIN Product p ON oi.product_id = p.product_id JOIN `Order` o ON oi.order_id = o.order_id GROUP BY p.name, MONTH(o.order_date) ORDER BY total_sold DESC LIMIT 1")
        
        # 4. Min order value
        min_order = db.execute_query("SELECT MIN(total_amount) AS min_order FROM `Order`")
        
        # 5. Top 5 users with highest spending
        top_users = db.execute_query("SELECT u.name, SUM(o.total_amount) AS total_spent FROM User u JOIN `Order` o ON u.user_id = o.user_id GROUP BY u.user_id ORDER BY total_spent DESC LIMIT 5")
        
        # 6. Orders by status
        order_status = db.execute_query("SELECT status, COUNT(*) AS total_orders FROM `Order` GROUP BY status")
        
        # 7. Revenue per category
        category_revenue = db.execute_query("SELECT p.category, SUM(oi.price) AS revenue FROM OrderItem oi JOIN Product p ON oi.product_id = p.product_id GROUP BY p.category")
        
        # 8. Monthly revenue trend
        monthly_revenue = db.execute_query("SELECT MONTH(order_date) AS month, SUM(total_amount) AS revenue FROM `Order` GROUP BY MONTH(order_date)")
        
        return jsonify({
            'category_count': category_count,
            'monthly_orders': monthly_orders,
            'max_product': max_product,
            'min_order': min_order,
            'top_users': top_users,
            'order_status': order_status,
            'category_revenue': category_revenue,
            'monthly_revenue': monthly_revenue
        })
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    """Add product to cart (session-based)"""
    if 'user_id' not in session:
        return jsonify({'error': 'Please login first'}), 401
    
    product_id = request.form.get('product_id')
    quantity = int(request.form.get('quantity', 1))
    
    if 'cart' not in session:
        session['cart'] = {}
    
    if product_id in session['cart']:
        session['cart'][product_id] += quantity
    else:
        session['cart'][product_id] = quantity
    
    session.modified = True
    return jsonify({'success': True, 'message': 'Product added to cart!'})

@app.route('/cart')
def view_cart():
    """View cart contents"""
    if 'user_id' not in session:
        return redirect(url_for('login'))
    
    cart_items = []
    total = 0
    
    if 'cart' in session:
        for product_id, quantity in session['cart'].items():
            product = db.get_product_by_id(int(product_id))
            if product:
                item_total = product['price'] * quantity
                cart_items.append({
                    'product': product,
                    'quantity': quantity,
                    'total': item_total
                })
                total += item_total
    
    return render_template('cart.html', cart_items=cart_items, total=total)

@app.route('/logout')
def logout():
    """Logout user/admin"""
    session.clear()
    return redirect(url_for('login'))

@app.route('/api/products')
def get_products():
    """API endpoint to get products"""
    category = request.args.get('category')
    products = db.get_products_by_category(category)
    return jsonify(products)

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
