import os

class Config:
    SECRET_KEY = os.getenv('SECRET_KEY') or 'your_default_secret_key'
    SUPABASE_URL = os.getenv('SUPABASE_URL') or 'https://wnirmxzrajunmgpzxeur.supabase.co'
    SUPABASE_KEY = os.getenv('SUPABASE_KEY') or 'eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiJzdXBhYmFzZSIsInJlZiI6InduaXJteHpyYWp1bm1ncHp4ZXVyIiwicm9sZSI6ImFub24iLCJpYXQiOjE3NTgwODAzMzMsImV4cCI6MjA3MzY1NjMzM30.f27K39HP0XqsIr57RhcSnZs_X5yIhK7tcqxecW4pH5o'
ADMIN_EMAILS = os.getenv('ADMIN_EMAILS', 'admin@example.com').split(',')
ADMIN_PASSWORD = os.getenv('ADMIN_PASSWORD', 'admin123')

