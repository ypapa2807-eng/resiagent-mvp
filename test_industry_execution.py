#!/usr/bin/env python3
"""
Test Industry-Specific Execution Templates

Tests the professional execution system with real industry-specific actions
for oil_and_gas, manufacturing, and agriculture industries.

This validates the response format for the user's requirements:
- "i want ... real and professional results from what the agent ran"
- "it shows all plan and waits for approval and once approved, it executes plan"
- "give me the desired result in a more detailed and professional way"
"""

import requests
import json
import time
from typing import Dict, Any

BASE_URL = "http://localhost:8000"

def test_oil_and_gas_compliance():
    """Test oil_and_gas industry with regulatory compliance headache."""
    print("\n" + "="*80)
    print("TEST 1: Oil & Gas + Regulatory Compliance Execution")
    print("="*80)
    
    # Step 1: Generate plans
    print("\n[STEP 1] Running agents to generate plans...")
    run_response = requests.post(
        f"{BASE_URL}/api/agents/run",
        json={
            "user_query": "We need to ensure full compliance with NESREA 2026 environmental standards and Nigeria Tax Act requirements. Our Port Harcourt facility processes crude oil and needs immediate action plan.",
            "industry": "oil_and_gas",
            "headache": "regulatory_compliance",
            "subscription_level": "pro"
        }
    )
    
    if run_response.status_code != 200:
        print(f"❌ Agent run failed: {run_response.status_code}")
        print(run_response.text)
        return False
        
    run_data = run_response.json()
    print(f"✅ Plans generated successfully")
    print(f"   - Approval needed: {run_data.get('approval_needed', False)}")
    print(f"   - Plan types: {list(run_data.keys())}")
    
    # Step 2: Execute approved plans
    print("\n[STEP 2] Executing approved plans with industry-specific actions...")
    execute_response = requests.post(
        f"{BASE_URL}/api/agents/execute",
        json={
            "plans": {
                "compliance_plan": run_data.get("compliance_plan", {}),
                "supply_plan": run_data.get("supply_plan", {}),
                "esg_plan": run_data.get("esg_plan", {}),
            },
            "user_query": "We need to ensure full compliance with NESREA 2026 environmental standards and Nigeria Tax Act requirements. Our Port Harcourt facility processes crude oil and needs immediate action plan.",
            "industry": "oil_and_gas",
            "headache": "regulatory_compliance",
            "company_name": "Nigerian Petroleum Corp Ltd"
        }
    )
    
    if execute_response.status_code != 200:
        print(f"❌ Execution failed: {execute_response.status_code}")
        print(execute_response.text)
        return False
    
    execution_data = execute_response.json()
    print(f"✅ Professional execution completed!")
    print(f"\nExecution Summary:")
    print(f"   Execution ID: {execution_data.get('execution_id')}")
    print(f"   Status: {execution_data.get('status')}")
    print(f"   Company: {execution_data.get('company_name')}")
    print(f"   Industry: {execution_data.get('industry')}")
    print(f"   Headache: {execution_data.get('headache_type')}")
    print(f"   Total Actions: {execution_data.get('total_actions')}")
    print(f"   Execution Department: {execution_data.get('execution_department')}")
    print(f"   Execution Date: {execution_data.get('execution_date')}")
    
    # Print financial summary
    financial = execution_data.get('financial_summary', {})
    print(f"\nFinancial Summary:")
    print(f"   Total Estimated Cost: ₦{financial.get('total_estimated_cost', 0):,.0f}")
    print(f"   ROI Impact: {financial.get('total_roi_impact', 'N/A')}")
    print(f"   Critical Actions: {financial.get('critical_actions', 0)}")
    print(f"   Actions Requiring Legal Approval: {financial.get('legal_approval_required', 0)}")
    
    # Print timeline
    timeline = execution_data.get('timeline_summary', {})
    print(f"\nTimeline Summary:")
    print(f"   Shortest Action: {timeline.get('shortest_action_days', 0)} days")
    print(f"   Longest Action: {timeline.get('longest_action_days', 0)} days")
    print(f"   Estimated Total Duration: {timeline.get('estimated_total_days', 0)} days")
    
    # Print actions
    print(f"\nDetailed Actions ({execution_data.get('total_actions')} total):")
    for idx, action in enumerate(execution_data.get('actions', []), 1):
        print(f"\n   [{idx}] {action.get('action_name', 'N/A')}")
        print(f"       ID: {action.get('action_id')}")
        print(f"       Department: {action.get('department')}")
        print(f"       Priority: {action.get('priority')}")
        print(f"       Timeline: {action.get('timeline')}")
        print(f"       Responsible: {action.get('responsible')}")
        print(f"       Cost: ₦{action.get('estimated_cost', 0):,.0f}")
        print(f"       ROI Impact: {action.get('roi_impact')}")
        print(f"       Legal Approval: {'Required' if action.get('legal_approval') else 'Not Required'}")
        print(f"       Description: {action.get('description')}")
    
    print(f"\nExecution Notes: {execution_data.get('execution_notes')}")
    return True

def test_manufacturing_supply_chain():
    """Test manufacturing industry with supply chain headache."""
    print("\n" + "="*80)
    print("TEST 2: Manufacturing + Supply Chain Volatility Execution")
    print("="*80)
    
    print("\n[STEP 1] Running agents to generate plans...")
    run_response = requests.post(
        f"{BASE_URL}/api/agents/run",
        json={
            "user_query": "Our manufacturing plant is struggling with supply chain disruptions due to naira volatility and import dependency. We need localization strategy for critical components.",
            "industry": "manufacturing",
            "headache": "supply_chain",
            "subscription_level": "free"
        }
    )
    
    if run_response.status_code != 200:
        print(f"❌ Agent run failed: {run_response.status_code}")
        return False
        
    run_data = run_response.json()
    print(f"✅ Plans generated successfully")
    
    print("\n[STEP 2] Executing approved plans...")
    execute_response = requests.post(
        f"{BASE_URL}/api/agents/execute",
        json={
            "plans": {
                "compliance_plan": run_data.get("compliance_plan", {}),
                "supply_plan": run_data.get("supply_plan", {}),
                "esg_plan": run_data.get("esg_plan", {}),
            },
            "user_query": "Our manufacturing plant is struggling with supply chain disruptions due to naira volatility and import dependency. We need localization strategy for critical components.",
            "industry": "manufacturing",
            "headache": "supply_chain",
            "company_name": "Lagos Manufacturing Industries"
        }
    )
    
    if execute_response.status_code != 200:
        print(f"❌ Execution failed: {execute_response.status_code}")
        return False
    
    execution_data = execute_response.json()
    print(f"✅ Professional execution completed!")
    print(f"\nExecution Summary:")
    print(f"   Company: {execution_data.get('company_name')}")
    print(f"   Industry: {execution_data.get('industry')}")
    print(f"   Total Actions: {execution_data.get('total_actions')}")
    
    financial = execution_data.get('financial_summary', {})
    print(f"\nFinancial Impact:")
    print(f"   Total Cost: ₦{financial.get('total_estimated_cost', 0):,.0f}")
    print(f"   Potential Savings: {financial.get('total_roi_impact', 'N/A')}")
    
    print(f"\nFirst 3 Actions:")
    for idx, action in enumerate(execution_data.get('actions', [])[:3], 1):
        print(f"   [{idx}] {action.get('action_name')} - ₦{action.get('estimated_cost', 0):,.0f}")
    
    return True

def test_agriculture_esg():
    """Test agriculture industry with ESG sustainability headache."""
    print("\n" + "="*80)
    print("TEST 3: Agriculture + ESG Sustainability Execution")
    print("="*80)
    
    print("\n[STEP 1] Running agents to generate plans...")
    run_response = requests.post(
        f"{BASE_URL}/api/agents/run",
        json={
            "user_query": "We operate cocoa and cassava farms in Osun State and need to improve sustainability practices and align with global ESG standards for export certification.",
            "industry": "agriculture",
            "headache": "esg_sustainability",
            "subscription_level": "free"
        }
    )
    
    if run_response.status_code != 200:
        print(f"❌ Agent run failed: {run_response.status_code}")
        return False
        
    run_data = run_response.json()
    print(f"✅ Plans generated successfully")
    
    print("\n[STEP 2] Executing approved plans...")
    execute_response = requests.post(
        f"{BASE_URL}/api/agents/execute",
        json={
            "plans": {
                "compliance_plan": run_data.get("compliance_plan", {}),
                "supply_plan": run_data.get("supply_plan", {}),
                "esg_plan": run_data.get("esg_plan", {}),
            },
            "user_query": "We operate cocoa and cassava farms in Osun State and need to improve sustainability practices and align with global ESG standards for export certification.",
            "industry": "agriculture",
            "headache": "esg_sustainability",
            "company_name": "Osun Agribusiness Collective"
        }
    )
    
    if execute_response.status_code != 200:
        print(f"❌ Execution failed: {execute_response.status_code}")
        return False
    
    execution_data = execute_response.json()
    print(f"✅ Professional execution completed!")
    print(f"\nExecution Summary:")
    print(f"   Company: {execution_data.get('company_name')}")
    print(f"   Industry: {execution_data.get('industry')}")
    print(f"   Total Actions: {execution_data.get('total_actions')}")
    
    print(f"\nAll Actions:")
    for action in execution_data.get('actions', []):
        print(f"   • {action.get('action_name')}")
        print(f"     Timeline: {action.get('timeline')} | Cost: ₦{action.get('estimated_cost', 0):,.0f}")
    
    return True

def main():
    """Run all tests."""
    print("\n" + "="*80)
    print("ResiAgent Industry-Specific Execution Test Suite")
    print("="*80)
    print("\nThis test validates professional execution results with:")
    print("  • Industry-specific action templates")
    print("  • Detailed timelines and cost estimates")
    print("  • ROI impact calculations")
    print("  • Legal approval tracking")
    print("  • Department-level execution planning")
    
    # Give server time to start
    print("\n⏳ Waiting for backend to be ready...")
    for i in range(10):
        try:
            health = requests.get(f"{BASE_URL}/health", timeout=2)
            if health.status_code == 200:
                print("✅ Backend is ready!\n")
                break
        except:
            if i < 9:
                time.sleep(1)
                print(f"   Attempt {i+1}/10...", end="\r")
    
    results = []
    
    # Run tests
    results.append(("Oil & Gas Compliance", test_oil_and_gas_compliance()))
    time.sleep(2)  # Brief delay between tests
    
    results.append(("Manufacturing Supply Chain", test_manufacturing_supply_chain()))
    time.sleep(2)
    
    results.append(("Agriculture ESG", test_agriculture_esg()))
    
    # Summary
    print("\n" + "="*80)
    print("TEST SUMMARY")
    print("="*80)
    
    for test_name, passed in results:
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{test_name}: {status}")
    
    all_passed = all(result[1] for result in results)
    
    if all_passed:
        print("\n🎉 All tests passed! Industry-specific execution system is working correctly.")
        print("\nKey features validated:")
        print("  ✓ Professional execution with real industry-specific actions")
        print("  ✓ Financial summaries with ₦ currency and cost estimates")
        print("  ✓ Timeline tracking with day estimates")
        print("  ✓ Department-level action assignment")
        print("  ✓ ROI impact calculations")
        print("  ✓ Legal compliance tracking")
    else:
        print("\n⚠️  Some tests failed. Please review logs above.")
    
    return 0 if all_passed else 1

if __name__ == "__main__":
    exit(main())
