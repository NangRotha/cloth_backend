#!/usr/bin/env python3
"""
Script to add Google OAuth fields to the users table
"""
import sqlite3
import sys

def add_google_oauth_fields():
    try:
        # Connect to the database
        conn = sqlite3.connect('cloth.db')
        cursor = conn.cursor()
        
        # Add new columns to users table
        cursor.execute('ALTER TABLE users ADD COLUMN google_id TEXT')
        cursor.execute('ALTER TABLE users ADD COLUMN avatar_url TEXT')
        cursor.execute('ALTER TABLE users ADD COLUMN provider TEXT DEFAULT "email"')
        
        # Make username and hashed_password nullable
        # SQLite doesn't support ALTER COLUMN directly, so we need to recreate the table
        cursor.execute('''
            CREATE TABLE users_new (
                id INTEGER PRIMARY KEY,
                username TEXT UNIQUE,
                email TEXT UNIQUE NOT NULL,
                hashed_password TEXT,
                full_name TEXT,
                phone TEXT,
                address TEXT,
                is_active BOOLEAN DEFAULT 1,
                is_admin BOOLEAN DEFAULT 0,
                google_id TEXT UNIQUE,
                avatar_url TEXT,
                provider TEXT DEFAULT "email",
                created_at TIMESTAMP,
                updated_at TIMESTAMP
            )
        ''')
        
        # Copy data from old table to new table
        cursor.execute('''
            INSERT INTO users_new (
                id, username, email, hashed_password, full_name, phone, address,
                is_active, is_admin, created_at, updated_at
            )
            SELECT 
                id, username, email, hashed_password, full_name, phone, address,
                is_active, is_admin, created_at, updated_at
            FROM users
        ''')
        
        # Drop old table and rename new table
        cursor.execute('DROP TABLE users')
        cursor.execute('ALTER TABLE users_new RENAME TO users')
        
        # Commit changes
        conn.commit()
        print("✅ Google OAuth fields added successfully to users table")
        
    except sqlite3.OperationalError as e:
        if "duplicate column name" in str(e):
            print("✅ Google OAuth fields already exist in users table")
        else:
            print(f"❌ Error: {e}")
            sys.exit(1)
    except Exception as e:
        print(f"❌ Error: {e}")
        sys.exit(1)
    finally:
        conn.close()

if __name__ == "__main__":
    add_google_oauth_fields()
