# Restaurant Order & Billing System

A Python-based command-line food ordering and billing engine featuring strict input sanitization, real-time inventory tracking, membership-based discounts, and preparation time estimation.

## Features
* **Customer & Input Validation:** Validates full name formatting, 10-digit mobile numbers, numeric quantities, stock limits, and prevents duplicate item entries.
* **Dynamic Menu & Stock Management:** Uses dictionaries and tuples to store item pricing (`INR`), preparation time, and available stock, automatically deducting ordered quantities after checkout.
* **Tiered Membership Discounts:** Applies automatic discounts based on membership tier:
  * **Silver:** 5%
  * **Gold:** 10%
  * **Platinum:** 15%
* **Smart Preparation Time:** Calculates estimated order readiness based on the maximum preparation time among the selected items.

## Menu Structure
| Item | Price (₹) | Prep Time (Mins) | Initial Stock |
| :--- | :---: | :---: | :---: |
| Paneer Paratha | 120 | 15 | 10 |
| Aloo Paratha | 80 | 10 | 8 |
| Gobi Paratha | 100 | 12 | 9 |
| Burger | 150 | 20 | 5 |
| Pizza | 250 | 30 | 4 |

## How to Run
1. Ensure Python 3 is installed on your system.
2. Run the script in your terminal or VS Code:
   ```bash
   python food_ordering_system.py
