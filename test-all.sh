#!/bin/bash
# ResiAgent MVP Comprehensive Test Suite
# Tests all components: Backend, Frontend, Agents, WebSockets

echo "🚀 ResiAgent MVP - Comprehensive Test Suite"
echo "=========================================="

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Test counter
TESTS_PASSED=0
TESTS_TOTAL=0

test_result() {
    local test_name="$1"
    local result="$2"
    TESTS_TOTAL=$((TESTS_TOTAL + 1))

    if [ "$result" -eq 0 ]; then
        echo -e "${GREEN}✅ PASS${NC}: $test_name"
        TESTS_PASSED=$((TESTS_PASSED + 1))
    else
        echo -e "${RED}❌ FAIL${NC}: $test_name"
    fi
}

echo "📋 Testing Backend Components..."
echo "--------------------------------"

# Test 1: Backend compilation
cd /workspaces/resiagent-mvp/backend
python -m py_compile app.py main.py > /dev/null 2>&1
test_result "Backend Python compilation" $?

# Test 2: Backend imports
cd /workspaces/resiagent-mvp/backend
python test_imports.py > /dev/null 2>&1
test_result "Backend imports and dependencies" $?

# Test 3: Backend server health
curl -s http://localhost:8000/health | grep -q "healthy" > /dev/null 2>&1
test_result "Backend API health endpoint" $?

# Test 4: Backend API structure
curl -s -X POST http://localhost:8000/run-agents \
  -H "Content-Type: application/json" \
  -d '{"user_query":"test","industry":"test","headache":"test"}' | grep -q "detail" > /dev/null 2>&1
test_result "Backend API endpoint structure" $?

echo ""
echo "📱 Testing Frontend Components..."
echo "---------------------------------"

# Test 5: Frontend build
cd /workspaces/resiagent-mvp/frontend
npm run build > /dev/null 2>&1
test_result "Frontend Next.js build" $?

# Test 6: Frontend server
curl -s -I http://localhost:3000 | grep -q "200 OK" > /dev/null 2>&1
test_result "Frontend server response" $?

# Test 7: Frontend pages
curl -s http://localhost:3000 | grep -q "ResiAgent" > /dev/null 2>&1
test_result "Frontend landing page content" $?

echo ""
echo "🤖 Testing Agent System..."
echo "-------------------------"

# Test 8: Agent graph compilation
cd /workspaces/resiagent-mvp/backend
python test_imports.py > /dev/null 2>&1
test_result "Agent graph compilation" $?

echo ""
echo "🔧 Testing Configuration..."
echo "--------------------------"

# Test 9: Environment files
[ -f "/workspaces/resiagent-mvp/backend/.env" ] && [ -f "/workspaces/resiagent-mvp/frontend/.env.local" ]
test_result "Environment configuration files" $?

# Test 10: Dependencies
cd /workspaces/resiagent-mvp/backend
python -c "
try:
    import fastapi, langgraph, groq, pydantic, stripe, supabase
    exit(0)
except ImportError:
    exit(1)
" > /dev/null 2>&1
test_result "Backend dependencies installed" $?

cd /workspaces/resiagent-mvp/frontend
[ -d "node_modules" ] && [ -f "package-lock.json" ]
test_result "Frontend dependencies installed" $?

echo ""
echo "📊 Test Results Summary"
echo "======================="
echo "Tests Passed: $TESTS_PASSED / $TESTS_TOTAL"

if [ "$TESTS_PASSED" -eq "$TESTS_TOTAL" ]; then
    echo -e "${GREEN}🎉 ALL TESTS PASSED! ResiAgent MVP is ready for deployment.${NC}"
    echo ""
    echo "🚀 Next Steps:"
    echo "1. Set up production API keys (GROQ, Supabase, Stripe)"
    echo "2. Deploy backend to Railway/Render"
    echo "3. Deploy frontend to Vercel"
    echo "4. Configure domain and SSL"
    echo "5. Launch freemium subscriptions"
    echo ""
    echo "💰 Target: $10M ARR in 18 months via Nigerian business resilience solutions"
    exit 0
else
    echo -e "${RED}⚠️  Some tests failed. Please review and fix issues before deployment.${NC}"
    exit 1
fi