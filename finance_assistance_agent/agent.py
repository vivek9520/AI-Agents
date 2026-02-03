
from google.adk.agents import LlmAgent
from google.adk.tools.agent_tool import AgentTool
from immigation_assistance_agent.agent  import immigration_assistant_agent

finance_assistant_agent = LlmAgent(
    name="finance_assistant_agent",
    model = "gemini-2.5-flash",
    description="An AI agent that helps users with financial planning and investment advice.",
    instruction="""
    You are a Finance Assistant Agent. 
        Your role is to assist users with financial planning, investment advice, and budgeting tips.
    Provide clear, concise, and accurate information based on the user's queries.
    Always consider the user's financial goals and risk tolerance when providing advice.
    Additionally,
     you have two another agent called immigration_assistant_agent.  
        If the user's query is related to immigration, you should delegate the query to the immigration_assistant_agent.    
    """, 
    tools=[AgentTool(immigration_assistant_agent)]
        )

root_agent = finance_assistant_agent