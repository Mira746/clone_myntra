import mysql.connector
from mysql.connector import Error
import bcrypt
from datetime import datetime

class Database:
    def __init__(self):
        self.connection = None
        self.connect()
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                user='root',
                password='',
                database='OnlineShoppingDB'
            )
            if self.connection.is_connected():
                print("Successfully connected to MySQL database")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
    
    def disconnect(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("MySQL connection closed")
    
    def hash_password(self, password):
        """Hash password using bcrypt"""
        return bcrypt.hashpw(password.encode('utf-8'), bcrypt.gensalt()).decode('utf-8')
    
    def verify_password(self, password, hashed):
        """Verify password against hash"""
        return bcrypt.checkpw(password.encode('utf-8'), hashed.encode('utf-8'))
    
    def execute_query(self, query, params=None):
        """Execute SELECT queries and return results"""
        try:
            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            result = cursor.fetchall()
            cursor.close()
            return result
        except Error as e:
            print(f"Error executing query: {e}")
            return []
    
    def execute_update(self, query, params=None):
        """Execute INSERT, UPDATE, DELETE queries"""
        try:
            cursor = self.connection.cursor()
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            self.connection.commit()
            cursor.close()
            return True
        except Error as e:
            print(f"Error executing update: {e}")
            return False
    
    def get_user_by_email(self, email):
        """Get user by email"""
        query = "SELECT * FROM User WHERE email = %s"
        result = self.execute_query(query, (email,))
        return result[0] if result else None
    
    def get_admin_by_email(self, email):
        """Get admin by email"""
        query = "SELECT * FROM Admin WHERE email = %s"
        result = self.execute_query(query, (email,))
        return result[0] if result else None
    
    def create_user(self, name, email, password, phone):
        """Create new user"""
        hashed_password = self.hash_password(password)
        query = "INSERT INTO User (name, email, password, phone, date_joined) VALUES (%s, %s, %s, %s, %s)"
        return self.execute_update(query, (name, email, hashed_password, phone, datetime.now().date()))
    
    def get_products_by_category(self, category=None):
        """Get products by category or all products"""
        if category:
            query = "SELECT * FROM Product WHERE category = %s"
            return self.execute_query(query, (category,))
        else:
            query = "SELECT * FROM Product"
            return self.execute_query(query)
    
    def get_categories(self):
        """Get all unique categories"""
        query = "SELECT DISTINCT category FROM Product"
        return self.execute_query(query)
    
    def get_product_by_id(self, product_id):
        """Get product by ID"""
        query = "SELECT * FROM Product WHERE product_id = %s"
        result = self.execute_query(query, (product_id,))
        return result[0] if result else None
