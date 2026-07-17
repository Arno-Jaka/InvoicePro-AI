import json
import sqlite3
from pathlib import Path


def _find_user_db(user_id: str) -> str:
    candidates = [
        Path.home() / "Desktop" / "project" / "InvoicePro" / "InvoicePro" / "invoices.db",
        Path("/tmp") / f"{user_id}_invoices.db",
    ]
    for p in candidates:
        if p.exists():
            return str(p)
    return str(candidates[0])


def query_invoices(user_id: str = "default") -> str:
    """
    Get all invoices for the user. Returns a JSON string with invoice data
    including client name, amount, status, tax breakdown, and date.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, clientName, customerPhone, amount, date, status, "
            "vatAmount, nhilAmount, getFundAmount "
            "FROM invoices ORDER BY id DESC"
        )
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return json.dumps({"invoices": rows, "count": len(rows)}, default=str)
    except Exception as e:
        return json.dumps({"error": str(e), "invoices": [], "count": 0})


def query_customers(user_id: str = "default") -> str:
    """
    Get all customers. Returns a JSON string with customer data
    including name, phone, email, and address.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, phone_number, email, address FROM customers ORDER BY name")
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return json.dumps({"customers": rows, "count": len(rows)}, default=str)
    except Exception as e:
        return json.dumps({"error": str(e), "customers": [], "count": 0})


def query_items(user_id: str = "default") -> str:
    """
    Get all items in the product/service catalog. Returns a JSON string
    with item data including name, unit price, and description.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT id, name, unit_price, description FROM items ORDER BY name")
        rows = [dict(row) for row in cursor.fetchall()]
        conn.close()
        return json.dumps({"items": rows, "count": len(rows)}, default=str)
    except Exception as e:
        return json.dumps({"error": str(e), "items": [], "count": 0})


def query_company_profile(user_id: str = "default") -> str:
    """
    Get the company profile. Returns business name, address, contact number,
    and logo path.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM company_profiles WHERE id = 1")
        row = cursor.fetchone()
        conn.close()
        if row:
            return json.dumps({"profile": dict(row)}, default=str)
        return json.dumps({"profile": None, "message": "No company profile set up yet"})
    except Exception as e:
        return json.dumps({"error": str(e), "profile": None})


def query_unpaid_invoices(user_id: str = "default") -> str:
    """
    Get all unpaid (Pending) invoices. Returns invoices with status 'Pending'
    including amount and tax breakdown.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        cursor = conn.cursor()
        cursor.execute(
            "SELECT id, clientName, customerPhone, amount, date, status, "
            "vatAmount, nhilAmount, getFundAmount "
            "FROM invoices WHERE status = 'Pending' ORDER BY id DESC"
        )
        rows = [dict(row) for row in cursor.fetchall()]
        total = sum(
            r["amount"] + r["vatAmount"] + r["nhilAmount"] + r["getFundAmount"]
            for r in rows
        )
        conn.close()
        return json.dumps(
            {"unpaid_invoices": rows, "count": len(rows), "total_receivable": round(total, 2)},
            default=str,
        )
    except Exception as e:
        return json.dumps({"error": str(e), "unpaid_invoices": [], "count": 0})


def query_tax_summary(user_id: str = "default") -> str:
    """
    Get a summary of all taxes collected/owed across all invoices.
    Returns total VAT, NHIL, GETFund, and combined statutory tax.
    """
    db_path = _find_user_db(user_id)
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        cursor.execute(
            "SELECT "
            "COALESCE(SUM(vatAmount), 0) as total_vat, "
            "COALESCE(SUM(nhilAmount), 0) as total_nhil, "
            "COALESCE(SUM(getFundAmount), 0) as total_getfund, "
            "COALESCE(SUM(amount), 0) as total_base, "
            "COUNT(*) as invoice_count "
            "FROM invoices"
        )
        row = cursor.fetchone()
        conn.close()
        return json.dumps({
            "total_vat": round(row[0], 2),
            "total_nhil": round(row[1], 2),
            "total_getfund": round(row[2], 2),
            "total_base_amount": round(row[3], 2),
            "total_statutory_tax": round(row[0] + row[1] + row[2], 2),
            "total_invoices": row[4],
        })
    except Exception as e:
        return json.dumps({"error": str(e)})
