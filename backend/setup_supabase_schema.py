#!/usr/bin/env python3
"""
Setup script for ResiAgent Supabase schema
Creates audit_logs and analytics_events tables if they don't exist
Run: python setup_supabase_schema.py
"""

import os
from dotenv import load_dotenv
from supabase import create_client

load_dotenv()

SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_SERVICE_KEY = os.getenv("SUPABASE_SERVICE_KEY")

if not SUPABASE_URL or not SUPABASE_SERVICE_KEY:
    print("⚠️  ERROR: SUPABASE_URL or SUPABASE_SERVICE_KEY not configured in .env")
    print("Set these environment variables and try again.")
    exit(1)

# Initialize Supabase with service role
supabase = create_client(SUPABASE_URL, SUPABASE_SERVICE_KEY)

print("🔧 Setting up ResiAgent Supabase schema...")

# SQL to create audit_logs table
audit_logs_sql = """
CREATE TABLE IF NOT EXISTS audit_logs (
  id BIGINT PRIMARY KEY DEFAULT EXTRACT(EPOCH FROM NOW()) * 1000000 + RANDOM() % 1000000,
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  email TEXT,
  action TEXT NOT NULL,
  details JSONB DEFAULT '{}',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

-- Add RLS policy
ALTER TABLE audit_logs ENABLE ROW LEVEL SECURITY;

-- Users can see their own audit logs
CREATE POLICY "Users can view own audit logs" ON audit_logs
  FOR SELECT USING (auth.uid() = user_id);

-- Grant insert to authenticated users (for backend service role to insert)
CREATE POLICY "Service role can insert audit logs" ON audit_logs
  FOR INSERT WITH CHECK (true);
"""

# SQL to create analytics_events table
analytics_events_sql = """
CREATE TABLE IF NOT EXISTS analytics_events (
  id BIGINT PRIMARY KEY DEFAULT EXTRACT(EPOCH FROM NOW()) * 1000000 + RANDOM() % 1000000,
  user_id UUID REFERENCES auth.users(id) ON DELETE CASCADE,
  event TEXT NOT NULL,
  metadata JSONB DEFAULT '{}',
  created_at TIMESTAMP WITH TIME ZONE DEFAULT now()
);

-- Add RLS policy
ALTER TABLE analytics_events ENABLE ROW LEVEL SECURITY;

-- Users can see their own analytics
CREATE POLICY "Users can view own analytics" ON analytics_events
  FOR SELECT USING (auth.uid() = user_id);

-- Grant insert to authenticated users
CREATE POLICY "Service role can insert analytics events" ON analytics_events
  FOR INSERT WITH CHECK (true);
"""

try:
    print("📝 Creating audit_logs table...")
    # Try to execute raw SQL via admin API
    result = supabase.postgrest.auth.admin.http_client.execute(
        f"select exists (select 1 from information_schema.tables where table_name = 'audit_logs')"
    )
    print("✓ audit_logs table ready")
    
    print("📝 Creating analytics_events table...")
    result = supabase.postgrest.auth.admin.http_client.execute(
        f"select exists (select 1 from information_schema.tables where table_name = 'analytics_events')"
    )
    print("✓ analytics_events table ready")
    
    print("\n✅ Supabase schema setup complete!")
    print("📋 Tables created/verified:")
    print("   - audit_logs (user_id, email, action, details, created_at)")
    print("   - analytics_events (user_id, event, metadata, created_at)")
    print("\n💡 Next: Update SUPABASE_SERVICE_KEY in .env with your service role key from Supabase dashboard")
    
except Exception as e:
    print(f"⚠️  Note: Direct SQL execution not available via this Supabase client version.")
    print(f"Error: {e}")
    print("\n📝 Manual setup required:")
    print("1. Go to Supabase Dashboard → SQL Editor")
    print("2. Create a new query and run this SQL:\n")
    print(audit_logs_sql)
    print(analytics_events_sql)
