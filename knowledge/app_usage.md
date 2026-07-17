# InvoicePro GH - Complete App Guide

## App Overview

InvoicePro is a mobile invoicing app for Ghanaian small business owners. It manages invoices, customers, items, and automatically calculates Ghanaian statutory taxes (VAT, NHIL, GETFund).

## Navigation & Layout

### Bottom Navigation Bar
A floating white bar at the bottom of the dashboard with 3 buttons:
- **Customers** (left) — people icon, opens customer list
- **Invoice** (center, primary/blue) — plus icon, creates a new invoice
- **Items** (right) — box icon, opens item catalog

### AI Assistant Button
- A **draggable blue floating button** with a sparkle icon (auto_awesome_rounded)
- Visible on **every screen** in the app (dashboard, customers, items, profile, etc.)
- Drag it anywhere on screen; position is saved between sessions
- Tap to open the AI chat window as a bottom sheet
- The chat supports asking about taxes, invoices, customers, items, business tips, and app navigation

### Dashboard (Home Screen)
- **Top bar:** App title "InvoicePro GH" on the left, profile icon (person circle) on the right
- **Summary cards:**
  - "Total Receivables" — total money owed by customers (unpaid invoices + taxes)
  - "Statutory Tax Due" — total tax liability across all invoices
- **Unpaid Invoices list:** Recent unpaid invoices with:
  - Client name and phone
  - Invoice amount and date
  - Status badge ("Pending" in orange)
  - Tax breakdown (VAT, NHIL, GETFund)
  - Green **"Remind"** button — opens WhatsApp with a pre-written payment reminder
- **Pull down** to refresh all data

### Create Invoice Screen
1. Tap the **Invoice** button (center) in the bottom nav
2. Select a customer from your list (or add new)
3. Enter: base amount, date, status (Paid/Pending), client TIN (optional)
4. Tax is auto-calculated:
   - VAT: 15%
   - NHIL: 2.5%
   - GETFund: 2.5%
5. Save to create the invoice

### Customers Screen
- Searchable list of all customers
- Each customer shows: name, phone, email, address
- Tap **+** (floating action button) to add a new customer
- Required: Name, Phone Number
- Optional: Email, Address
- Tap a customer to view/edit details

### Items Screen
- List of all products/services in your catalog
- Each item shows: name, unit price, description
- Tap **+** to add a new item
- Required: Name, Unit Price
- Optional: Description

### Profile Screen
- Access by tapping the **profile icon** (top-right of dashboard)
- Set up: Business name, Address, Contact number, Logo (optional)
- This info appears on generated invoices
- You can edit your profile at any time

### Company Profile Screen
- Detailed view of your business information
- Used when generating PDF invoices

## AI Chatbot Feature

- Opens as a **bottom sheet** when tapping the blue floating AI button
- The chat persists across open/close (conversation is not reset)
- Use the **trash icon** in the chat header to clear conversation
- Tap **X** to dismiss the chat
- If the AI suggests navigating to a screen (e.g., "Go to Customers"), the screen name appears as a **clickable link** that takes you there directly

## Data & Taxes

- All data is stored locally on the device (SQLite database)
- The AI can query your real data: invoices, customers, items, company profile
- Tax rates are fixed: VAT 15%, NHIL 2.5%, GETFund 2.5%
- Total tax per invoice = 20% of base amount
- The app calculates taxes automatically — you only enter the base amount

## PDF Export

- Invoices can be exported as PDF documents
- The PDF includes your company profile, customer details, tax breakdown, and total

## WhatsApp Reminders

- Available on unpaid invoices from the dashboard
- Tap the green "Remind" button to open WhatsApp
- A pre-written message is generated with: customer name, invoice amount, payment request
