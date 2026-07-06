#!/usr/bin/env python3
"""
LUXE E-Commerce Database Utilities
Backup, restore, and manage database operations
"""
import sqlite3
import json
import csv
from datetime import datetime
import os
import shutil

DATABASE = 'store.db'
BACKUP_DIR = 'backups'

def ensure_backup_dir():
    """Create backup directory if it doesn't exist"""
    if not os.path.exists(BACKUP_DIR):
        os.makedirs(BACKUP_DIR)
        print(f"✓ Created backup directory: {BACKUP_DIR}/")

def backup_database():
    """Create a backup of the database"""
    ensure_backup_dir()
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    backup_file = f'{BACKUP_DIR}/store_backup_{timestamp}.db'
    
    try:
        shutil.copy2(DATABASE, backup_file)
        print(f"✓ Database backed up to: {backup_file}")
        print(f"  Size: {os.path.getsize(backup_file) / 1024:.2f} KB")
        return backup_file
    except Exception as e:
        print(f"✗ Backup failed: {e}")
        return None

def restore_database(backup_file):
    """Restore database from backup"""
    if not os.path.exists(backup_file):
        print(f"✗ Backup file not found: {backup_file}")
        return False
    
    try:
        # Create current backup before restore
        current_backup = backup_database()
        print(f"  Created safety backup: {current_backup}")
        
        # Restore
        shutil.copy2(backup_file, DATABASE)
        print(f"✓ Database restored from: {backup_file}")
        return True
    except Exception as e:
        print(f"✗ Restore failed: {e}")
        return False

def export_products_json():
    """Export all products to JSON"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM products')
    products = [dict(row) for row in cursor.fetchall()]
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'{BACKUP_DIR}/products_export_{timestamp}.json'
    
    with open(filename, 'w') as f:
        json.dump(products, f, indent=2)
    
    conn.close()
    print(f"✓ Exported {len(products)} products to: {filename}")
    return filename

def export_products_csv():
    """Export all products to CSV"""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    
    cursor.execute('SELECT * FROM products')
    products = cursor.fetchall()
    
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    filename = f'{BACKUP_DIR}/products_export_{timestamp}.csv'
    
    if products:
        keys = products[0].keys()
        with open(filename, 'w', newline='') as f:
            writer = csv.DictWriter(f, fieldnames=keys)
            writer.writeheader()
            for product in products:
                writer.writerow(dict(product))
    
    conn.close()
    print(f"✓ Exported {len(products)} products to: {filename}")
    return filename

def import_products_json(filename):
    """Import products from JSON file"""
    if not os.path.exists(filename):
        print(f"✗ File not found: {filename}")
        return False
    
    with open(filename, 'r') as f:
        products = json.load(f)
    
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    imported = 0
    for product in products:
        try:
            cursor.execute('''
                INSERT INTO products (name, description, price, category, image, stock)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (
                product['name'],
                product['description'],
                product['price'],
                product['category'],
                product['image'],
                product.get('stock', 100)
            ))
            imported += 1
        except Exception as e:
            print(f"  ⚠ Skipped {product['name']}: {e}")
    
    conn.commit()
    conn.close()
    print(f"✓ Imported {imported} products")
    return True

def get_database_stats():
    """Display database statistics"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    print("\n" + "="*50)
    print("DATABASE STATISTICS")
    print("="*50)
    
    # Products
    cursor.execute('SELECT COUNT(*) FROM products')
    product_count = cursor.fetchone()[0]
    cursor.execute('SELECT SUM(stock) FROM products')
    total_stock = cursor.fetchone()[0] or 0
    print(f"Products: {product_count:,}")
    print(f"Total Stock: {total_stock:,} items")
    
    # Users
    cursor.execute('SELECT COUNT(*) FROM users')
    user_count = cursor.fetchone()[0]
    print(f"Users: {user_count:,}")
    
    # Orders
    cursor.execute('SELECT COUNT(*) FROM orders')
    order_count = cursor.fetchone()[0]
    cursor.execute('SELECT SUM(total) FROM orders')
    total_revenue = cursor.fetchone()[0] or 0
    print(f"Orders: {order_count:,}")
    print(f"Revenue: ${total_revenue:,.2f}")
    
    # Cart items
    cursor.execute('SELECT COUNT(*) FROM cart')
    cart_items = cursor.fetchone()[0]
    print(f"Active Cart Items: {cart_items:,}")
    
    # Categories
    cursor.execute('SELECT category, COUNT(*) as count FROM products GROUP BY category')
    print("\nProducts by Category:")
    for row in cursor.fetchall():
        print(f"  {row[0]}: {row[1]}")
    
    # Database size
    db_size = os.path.getsize(DATABASE) / 1024
    print(f"\nDatabase Size: {db_size:.2f} KB")
    
    conn.close()
    print("="*50 + "\n")

def clean_old_carts():
    """Clean up abandoned carts (older than 30 days)"""
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()
    
    cursor.execute('''
        DELETE FROM cart 
        WHERE created_at < datetime('now', '-30 days')
    ''')
    
    deleted = cursor.rowcount
    conn.commit()
    conn.close()
    
    print(f"✓ Cleaned {deleted} old cart items")
    return deleted

def reset_database():
    """Reset database to initial state"""
    print("\n⚠ WARNING: This will delete all data!")
    confirm = input("Type 'RESET' to confirm: ")
    
    if confirm != 'RESET':
        print("✗ Reset cancelled")
        return False
    
    # Backup current database
    backup_database()
    
    # Delete old database
    if os.path.exists(DATABASE):
        os.remove(DATABASE)
    
    # Reinitialize
    print("Reinitializing database...")
    from init_db import init_db
    init_db()
    
    print("✓ Database reset complete")
    return True

def list_backups():
    """List all available backups"""
    ensure_backup_dir()
    backups = [f for f in os.listdir(BACKUP_DIR) if f.endswith('.db')]
    
    if not backups:
        print("No backups found")
        return []
    
    print(f"\nAvailable backups ({len(backups)}):")
    print("-" * 60)
    
    for backup in sorted(backups, reverse=True):
        filepath = os.path.join(BACKUP_DIR, backup)
        size = os.path.getsize(filepath) / 1024
        mtime = datetime.fromtimestamp(os.path.getmtime(filepath))
        print(f"{backup:40} {size:8.2f} KB  {mtime.strftime('%Y-%m-%d %H:%M:%S')}")
    
    return backups

def main():
    """Main menu"""
    while True:
        print("\n" + "="*50)
        print("LUXE E-Commerce Database Utilities")
        print("="*50)
        print("1. Backup database")
        print("2. Restore database")
        print("3. Export products (JSON)")
        print("4. Export products (CSV)")
        print("5. Import products (JSON)")
        print("6. View statistics")
        print("7. Clean old carts")
        print("8. List backups")
        print("9. Reset database")
        print("0. Exit")
        print("="*50)
        
        choice = input("\nSelect option: ").strip()
        
        if choice == '1':
            backup_database()
        elif choice == '2':
            list_backups()
            backup_file = input("\nEnter backup filename: ").strip()
            restore_database(os.path.join(BACKUP_DIR, backup_file))
        elif choice == '3':
            ensure_backup_dir()
            export_products_json()
        elif choice == '4':
            ensure_backup_dir()
            export_products_csv()
        elif choice == '5':
            filename = input("Enter JSON filename: ").strip()
            import_products_json(filename)
        elif choice == '6':
            get_database_stats()
        elif choice == '7':
            clean_old_carts()
        elif choice == '8':
            list_backups()
        elif choice == '9':
            reset_database()
        elif choice == '0':
            print("\nGoodbye! 👋")
            break
        else:
            print("✗ Invalid option")

if __name__ == '__main__':
    main()
