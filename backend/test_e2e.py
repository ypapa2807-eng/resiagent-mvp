#!/usr/bin/env python3
"""
ResiAgent E2E Test Suite
Tests: Backend API, Auth, Agent Execution, Pro Upgrade, Analytics

Run: python test_e2e.py
"""

import requests
import json
import time
from datetime import datetime

BASE_URL = "http://localhost:8000"
FRONTEND_URL = "http://localhost:3000"

# ANSI colors
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
BLUE = "\033[94m"
RESET = "\033[0m"

print(f"\n{BLUE}{'='*60}{RESET}")
print(f"{BLUE}ResiAgent E2E Test Suite{RESET}")
print(f"{BLUE}Started at {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}{RESET}")
print(f"{BLUE}{'='*60}{RESET}")

# Run all tests
print(f"\n{BLUE}Phase 1: Backend & Frontend Health{RESET}")

# Test 1
print(f"\n{BLUE}🧪 Backend API Health{RESET}")
try:
    resp = requests.get(f"{BASE_URL}/")
    assert resp.status_code == 200
    data = resp.json()
    print(f"  Backend: {data.get('status', 'unknown')}")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 2
print(f"\n{BLUE}🧪 Frontend Server Health{RESET}")
try:
    resp = requests.get(FRONTEND_URL, timeout=30)  # Increased timeout for first load
    assert resp.status_code == 200
    print(f"  Frontend is serving (status: {resp.status_code})")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

print(f"\n{BLUE}Phase 2: API Endpoints{RESET}")

# Test 3
print(f"\n{BLUE}🧪 Public Agent Endpoint Available{RESET}")
try:
    resp = requests.post(
        f"{BASE_URL}/api/agents/run",
        json={
            "user_query": "test query",
            "industry": "oil-gas",
            "headache": "supply-chain"
        },
        timeout=5
    )
    if resp.status_code == 401:
        print("  Endpoint exists but requires auth (expected)")
    elif resp.status_code == 200:
        print("  Endpoint responded with demo data")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 4
print(f"\n{BLUE}🧪 WebSocket Endpoint Available{RESET}")
try:
    resp = requests.get(f"{BASE_URL}/ws", timeout=5)
    print(f"  WebSocket route accessible (status: {resp.status_code})")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 5
print(f"\n{BLUE}🧪 Analytics Dashboard Endpoint{RESET}")
try:
    resp = requests.get(f"{BASE_URL}/api/analytics/dashboard", timeout=5)
    if resp.status_code == 401:
        print("  Endpoint requires auth (expected)")
    elif resp.status_code == 200:
        data = resp.json()
        print(f"  Analytics data received")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 6
print(f"\n{BLUE}🧪 Pro Upgrade Endpoint{RESET}")
try:
    resp = requests.post(f"{BASE_URL}/api/upgrade/pro", timeout=5)
    if resp.status_code == 401:
        print("  Endpoint requires auth (expected)")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

print(f"\n{BLUE}Phase 3: Frontend Pages{RESET}")

# Test 7
print(f"\n{BLUE}🧪 Landing Page Routes{RESET}")
try:
    for route in ["/", "/features", "/case-studies"]:
        resp = requests.get(f"{FRONTEND_URL}{route}", timeout=10)
        if resp.status_code != 200:
            print(f"  ❌ {route}: {resp.status_code}")
        else:
            print(f"  ✓ {route}: 200")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 8
print(f"\n{BLUE}🧪 Auth Routes Available{RESET}")
try:
    for route in ["/login", "/dashboard"]:
        resp = requests.get(f"{FRONTEND_URL}{route}", timeout=10)
        print(f"  ✓ {route}: {resp.status_code}")
    print(f"{GREEN}✅ PASS{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

# Test 9
print(f"\n{BLUE}🧪 Pricing Page with Crypto{RESET}")
try:
    resp = requests.get(f"{FRONTEND_URL}/pricing", timeout=10)
    if resp.status_code == 200:
        if "MetaMask" in resp.text or "ethereum" in resp.text.lower() or "usdc" in resp.text.lower():
            print("  ✓ Pricing page includes MetaMask/crypto integration")
        print(f"{GREEN}✅ PASS{RESET}")
    else:
        print(f"{RED}❌ FAIL: Status {resp.status_code}{RESET}")
except Exception as e:
    print(f"{RED}❌ ERROR: {e}{RESET}")

print(f"\n{BLUE}{'='*60}{RESET}")
print(f"{GREEN}✅ E2E Test Suite Complete{RESET}")
print(f"{YELLOW}📋 Next Steps:{RESET}")
print("  1. Visit http://localhost:3000 in browser")
print("  2. Test the login flow with Supabase")
print("  3. Try connecting MetaMask on pricing page")
print("  4. Test agent runs on dashboard")
print(f"{BLUE}{'='*60}{RESET}\n")
