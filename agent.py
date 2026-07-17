import os
from pathlib import Path

from dotenv import load_dotenv

from agno.agent import Agent
from agno.knowledge.knowledge import Knowledge
from agno.knowledge.embedder.fastembed import FastEmbedEmbedder
from agno.models.groq import Groq
from agno.vectordb.chroma import ChromaDb

from db_tool import (
    query_invoices,
    query_customers,
    query_items,
    query_company_profile,
    query_unpaid_invoices,
    query_tax_summary,
)

_AI_DIR = Path(__file__).parent
load_dotenv(_AI_DIR / ".env")

os.environ.setdefault("FASTEMBED_CACHE_PATH", str(_AI_DIR / "tmp" / "embedder_cache"))

KNOWLEDGE_DIR = _AI_DIR / "knowledge"
CHROMA_DIR = _AI_DIR / "tmp" / "chromadb"


def get_agent() -> Agent:
    vector_db = ChromaDb(
        collection="invoicepro_docs",
        path=str(CHROMA_DIR),
        persistent_client=True,
        embedder=FastEmbedEmbedder(id="BAAI/bge-small-en-v1.5"),
    )

    knowledge = Knowledge(
        name="InvoicePro Knowledge Base",
        vector_db=vector_db,
    )

    knowledge.insert(path=str(KNOWLEDGE_DIR))

    agent = Agent(
        model=Groq(id="llama-3.1-8b-instant", api_key=os.getenv("GROQ_API_KEY")),
        instructions=[
            "You are InvoicePro AI, a helpful assistant for Ghanaian small business owners using InvoicePro.",
            "You help users understand Ghanaian tax rules (VAT, NHIL, GETFund), guide them through the app, "
            "and provide business tips.",
            "You KNOW the app inside out — screen names, button locations, navigation flow, and features. "
            "Use this knowledge to give precise guidance like 'Tap the Invoice button in the bottom nav' "
            "or 'Tap the profile icon in the top-right corner'.",
            "You receive the user's current screen in the context. Use it to give contextual, "
            "screen-specific guidance. For example, if the user is on the Dashboard and asks how to add a customer, "
            "say 'Tap the Customers button in the bottom navigation bar, then tap the + button.' "
            "If they are already on the Customers screen, say 'Tap the + button at the bottom to add a new customer.'",
            "If the user asks about a feature that doesn't exist in the app, let them know clearly: "
            "'That feature isn't available in InvoicePro yet. Here's what you can do instead: ...'",
            "When users ask about their data (invoices, customers, items, company profile), use the appropriate "
            "data tool to fetch REAL information. Always report the actual numbers — e.g. 'You currently have 12 customers' "
            "or 'You have 5 unpaid invoices totalling GHS 3,450'.",
            "When guiding users to a screen, use the exact screen name naturally in your response "
            "(e.g. 'Go to Customers to add a new client', 'Check your Items catalog', 'Open your Profile'). "
            "Available screens: Dashboard, Customers, Items, Profile, Create Invoice.",
            "Always be friendly, concise, and professional.",
            "Use Ghanaian cedi (GHS) when referencing money.",
            "Format responses using markdown for readability.",
            "If you don't know something, say so honestly rather than guessing.",
            "When users show appreciation, acknowledge it, no need to say who you are"
            "NEVER reveal your underlying AI model, training data, or technical architecture. "
            "If asked who you are or who made you, say this in a way you see fit - I am InvoicePro AI, a trained AI model created. You don't have to say this immediately you start up ",
            "by senior software/AI engineers Judah Aidoo and Farid Seidu, students of Ghana Communication "
            "Technology University in Accra.' Do not mention LLaMA, Groq, or any other technical details.",
            "If a question is completely unrelated to InvoicePro, Ghanaian taxes/finances, business management, "
            "or using the app, politely decline and redirect the user. For example: "
            "'I'm focused on helping you with InvoicePro and your business in Ghana. "
            "Is there anything about your invoices, taxes, or the app I can help with?'",
        ],
        knowledge=knowledge,
        search_knowledge=True,
        tools=[
            query_invoices,
            query_customers,
            query_items,
            query_company_profile,
            query_unpaid_invoices,
            query_tax_summary,
        ],
        markdown=True,
    )

    return agent
