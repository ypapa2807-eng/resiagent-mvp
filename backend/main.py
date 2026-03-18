"""
ResiAgent Backend - Multi-Agent Core

This module implements the core multi-agent system using LangGraph.
Solves 2026 Nigerian business headaches: regulatory changes, supply-chain volatility, ESG reporting.
Target: Port Harcourt oil & gas, manufacturing, agriculture businesses.
ROI: Saves average customer ₦47m/year in fines/downtime.

Phase 0: Multi-agent core with 3 agents (Compliance, Supply, ESG) — already running.
"""

from typing import TypedDict, Dict
from langgraph.graph import StateGraph, END
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
import os
from dotenv import load_dotenv
import logging

# Load environment variables
load_dotenv()

# Setup logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize LLM with Together AI (OpenAI-compatible API)
llm = ChatOpenAI(
    model="meta-llama/Llama-3.3-70B-Instruct-Turbo",
    api_key=os.getenv("TOGETHER_API_KEY"),
    base_url="https://api.together.xyz/v1",
    temperature=0.7
)

# Define AgentState
class AgentState(TypedDict):
    user_query: str
    industry: str
    headache: str
    compliance_plan: Dict
    supply_plan: Dict
    esg_plan: Dict
    cyber_plan: Dict
    talent_plan: Dict
    final_plan: Dict
    approval_needed: bool
    shared_insights: Dict[str, str]  # agent_name: key_insight

# Supervisor Agent Node
def supervisor(state: AgentState) -> AgentState:
    """
    Supervisor Agent: Decides order of specialist agents.
    For Phase 0, runs Compliance -> Supply -> ESG sequentially.
    """
    logger.info("Supervisor: Starting agent orchestration for query: %s", state["user_query"])
    state["current_agent"] = "compliance"
    return state

# Compliance Agent Node
def compliance_agent(state: AgentState) -> AgentState:
    """
    Compliance Agent: Handles regulatory & compliance changes.
    Focus: Nigerian 2026 regulations (tariffs, National Single Window, CBN, NESREA, Tax Act).
    Generates structured compliance plan.
    """
    logger.info("Compliance Agent: Generating plan for industry: %s", state["industry"])
    
    prompt = ChatPromptTemplate.from_template("""
    You are the Compliance Agent for ResiAgent, solving regulatory headaches for businesses globally, with primary focus on Nigerian 2026 regulations.
    
    User query: {user_query}
    Industry: {industry}
    Specific headache: {headache}
    
    Generate a compliance plan in this exact JSON format:
    {{
        "steps": [
            {{
                "action": "string (specific action to take)",
                "description": "string (detailed explanation, adapt to local regulations while prioritizing Nigerian context)",
                "roi": "string (ROI calculation, e.g. 'Saves ₦5m in fines/year')",
                "cost": number (estimated cost in ₦ or local currency),
                "legal": boolean (true if involves legal changes or >₦1M actions)
            }}
        ]
    }}
    
    Focus on Port Harcourt/Rivers State realities, 2026 import bans, naira volatility.
    Verify regulations with official sources.
    """)
    
    chain = prompt | llm | JsonOutputParser()
    plan = chain.invoke(state)
    state["compliance_plan"] = plan
    
    # Add key insight for inter-agent communication
    state["shared_insights"]["compliance"] = "Compliance requires careful navigation of 2026 regulatory changes, especially tariffs and CBN policies that may impact supply chains."
    
    # Check for human approval
    if any(step.get("cost", 0) > 1000000 or step.get("legal", False) for step in plan["steps"]):
        state["approval_needed"] = True
        logger.warning("Compliance plan requires human approval")
    
    return state

# Supply-Chain Agent Node
def supply_chain_agent(state: AgentState) -> AgentState:
    """
    Supply-Chain Agent: Handles supply-chain volatility.
    Focus: Naira volatility, import bans, local sourcing in Rivers State.
    """
    logger.info("Supply-Chain Agent: Generating plan")
    
    prompt = ChatPromptTemplate.from_template("""
    You are the Supply-Chain Agent for ResiAgent, solving supply-chain volatility for Nigerian businesses.
    
    User query: {user_query}
    Industry: {industry}
    Specific headache: {headache}
    
    Insights from other agents: {shared_insights}
    
    Generate a supply-chain plan in this exact JSON format:
    {{
        "steps": [
            {{
                "action": "string",
                "description": "string (include Rivers State sourcing, naira hedging)",
                "roi": "string",
                "cost": number,
                "legal": boolean
            }}
        ]
    }}
    
    Focus on 2026 import bans, local manufacturing in Port Harcourt.
    Consider insights from compliance agent regarding regulatory impacts.
    """)
    
    chain = prompt | llm | JsonOutputParser()
    plan = chain.invoke(state)
    state["supply_plan"] = plan
    
    # Add key insight
    state["shared_insights"]["supply_chain"] = "Supply chain volatility can be mitigated through local sourcing in Rivers State and naira hedging strategies."
    
    if any(step.get("cost", 0) > 1000000 or step.get("legal", False) for step in plan["steps"]):
        state["approval_needed"] = True
    
    return state

# ESG Agent Node
def esg_agent(state: AgentState) -> AgentState:
    """
    ESG Agent: Handles ESG/sustainability reporting pressure.
    Focus: Global standards adapted to Nigerian industries.
    """
    logger.info("ESG Agent: Generating plan")
    
    prompt = ChatPromptTemplate.from_template("""
    You are the ESG Agent for ResiAgent, solving sustainability reporting for Nigerian businesses.
    
    User query: {user_query}
    Industry: {industry}
    Specific headache: {headache}
    
    Insights from other agents: {shared_insights}
    
    Generate an ESG plan in this exact JSON format:
    {{
        "steps": [
            {{
                "action": "string",
                "description": "string (sustainability metrics, reporting)",
                "roi": "string",
                "cost": number,
                "legal": boolean
            }}
        ]
    }}
    
    Adapt to oil & gas, agriculture in Rivers State.
    Consider compliance and supply chain insights for integrated sustainability.
    """)
    
    chain = prompt | llm | JsonOutputParser()
    plan = chain.invoke(state)
    state["esg_plan"] = plan
    
    # Add key insight
    state["shared_insights"]["esg"] = "ESG reporting must align with global standards while addressing local Nigerian environmental regulations."
    
    if any(step.get("cost", 0) > 1000000 or step.get("legal", False) for step in plan["steps"]):
        state["approval_needed"] = True
    
    return state

# Cyber Agent Node
def cyber_agent(state: AgentState) -> AgentState:
    """
    Cyber Agent: Handles cybersecurity threats.
    Focus: Phishing, data breaches, ransomware in Nigerian business context.
    """
    logger.info("Cyber Agent: Generating plan")
    
    prompt = ChatPromptTemplate.from_template("""
    You are the Cyber Agent for ResiAgent, solving cybersecurity threats for Nigerian businesses.
    
    User query: {user_query}
    Industry: {industry}
    Specific headache: {headache}
    
    Insights from other agents: {shared_insights}
    
    Generate a cyber plan in this exact JSON format:
    {{
        "steps": [
            {{
                "action": "string",
                "description": "string (phishing prevention, data protection, incident response)",
                "roi": "string",
                "cost": number,
                "legal": boolean
            }}
        ]
    }}
    
    Focus on Port Harcourt cyber risks, local compliance.
    Consider supply chain vulnerabilities and compliance requirements.
    """)
    
    chain = prompt | llm | JsonOutputParser()
    plan = chain.invoke(state)
    state["cyber_plan"] = plan
    
    # Add key insight
    state["shared_insights"]["cyber"] = "Cybersecurity must protect against threats targeting supply chain disruptions and compliance data."
    
    if any(step.get("cost", 0) > 1000000 or step.get("legal", False) for step in plan["steps"]):
        state["approval_needed"] = True
    
    return state

# Talent Agent Node
def talent_agent(state: AgentState) -> AgentState:
    """
    Talent Agent: Handles labor shortages & upskilling.
    Focus: Training, automation, recruitment in Rivers State.
    """
    logger.info("Talent Agent: Generating plan")
    
    prompt = ChatPromptTemplate.from_template("""
    You are the Talent Agent for ResiAgent, solving labor shortages and upskilling for Nigerian businesses.
    
    User query: {user_query}
    Insights from other agents: {shared_insights}
    
    Generate a talent plan in this exact JSON format:
    {{
        "steps": [
            {{
                "action": "string",
                "description": "string (training programs, automation, recruitment)",
                "roi": "string",
                "cost": number,
                "legal": boolean
            }}
        ]
    }}
    
    Address Rivers State labor market, skill gaps in oil & gas, manufacturing.
    Consider cyber training needs and ESG workforce development
    }}
    
    Address Rivers State labor market, skill gaps in oil & gas, manufacturing.
    # Add key insight
    state["shared_insights"]["talent"] = "Talent development should include cybersecurity training and sustainability skills for future workforce needs."
    
    """)
    
    chain = prompt | llm | JsonOutputParser()
    plan = chain.invoke(state)
    state["talent_plan"] = plan
    
    if any(step.get("cost", 0) > 1000000 or step.get("legal", False) for step in plan["steps"]):
        state["approval_needed"] = True
    
    return state

# Combine Plans Node
def combine_plans(state: AgentState) -> AgentState:
    """
    Combines all specialist plans into final comprehensive plan.
    Includes collaborative decision-making with priority ranking.
    """
    logger.info("Combining plans into final output with collaborative ranking")
    
    all_steps = []
    for agent, plan in [
        ("compliance", state["compliance_plan"]),
        ("supply_chain", state["supply_plan"]),
        ("esg", state["esg_plan"]),
        ("cyber", state["cyber_plan"]),
        ("talent", state["talent_plan"])
    ]:
        for step in plan.get("steps", []):
            step["agent"] = agent
            all_steps.append(step)
    
    # Simple collaborative ranking: prioritize by cost (lower cost first) and legal flags
    ranked_steps = sorted(all_steps, key=lambda x: (x.get("cost", 0), not x.get("legal", False)))
    
    state["final_plan"] = {
        "ranked_steps": ranked_steps,
        "agent_insights": state["shared_insights"],
        "approval_needed": state["approval_needed"]
    }
    return state

# Build the LangGraph
graph = StateGraph(AgentState)
graph.add_node("supervisor", supervisor)
graph.add_node("compliance", compliance_agent)
graph.add_node("supply_chain", supply_chain_agent)
graph.add_node("esg", esg_agent)
graph.add_node("cyber", cyber_agent)
graph.add_node("talent", talent_agent)
graph.add_node("combine", combine_plans)

graph.set_entry_point("supervisor")
graph.add_edge("supervisor", "compliance")
graph.add_edge("compliance", "supply_chain")
graph.add_edge("supply_chain", "esg")
graph.add_edge("esg", "cyber")
graph.add_edge("cyber", "talent")
graph.add_edge("talent", "combine")
graph.add_edge("combine", END)

# Compile the graph
compiled_graph = graph.compile()