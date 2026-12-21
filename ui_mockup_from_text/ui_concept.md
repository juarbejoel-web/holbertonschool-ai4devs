# UI Concept - Expense Tracker ("Pocket Ledger")

## Purpose
Help users log daily expenses in under 10 seconds, see where their money goes each month, and stay within a monthly budget. The UI is mobile-first: big tap targets, one main action per screen, and spending shown visually instead of as raw tables.

## Users
- **Individuals**: track personal spending, set a monthly budget, and see which categories go over
- **Families / Households**: share expenses in one ledger, tag who paid, and split spending by category
- **Freelancers / Self-employed**: separate business from personal expenses and export them for taxes

## Core Screens
- **Dashboard**: current month total, remaining budget with a progress bar, spending by category (donut chart), recent transactions, and a floating "+" button to add an expense
- **Add Expense form**: large amount keypad, category picker (icon grid), date, payment method, note, "business expense" toggle, and Save button
- **History list with filters**: transactions grouped by day, search bar, filter chips (date range, category, payment method, person), and a running total for the filtered results

## Actions
- Create an expense (amount, category, date, method, note)
- View the total spent this month and the remaining budget
- View spending by category
- Search and filter past expenses by date, category, method or person
- Edit an entry (tap a row) and delete it (swipe left, with an undo toast)
- Set or change the monthly budget
- Export filtered expenses to CSV

## Visual Direction
- Clean, light theme with one accent color (teal) for primary actions; red only for over-budget warnings
- Category colors stay the same on every screen
- Bottom tab bar: Home, History, Add (+), Budgets, Settings
