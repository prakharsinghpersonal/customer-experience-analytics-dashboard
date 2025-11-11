# Data Directory

This directory contains sample datasets and data exports from Snowflake.

## Files

- `support_tickets_sample.csv`: Sample customer support ticket data (1M+ rows in production)
  - Export this file by running the SQL queries in `../sql/customer_support_trends.sql` in your Snowflake environment
  - Expected columns:
    - `customer_id`: Unique customer identifier
    - `ticket_id`: Unique ticket identifier
    - `created_at`: Ticket creation timestamp
    - `resolved_at`: Ticket resolution timestamp
    - `updated_at`: Last update timestamp
    - `priority`: Ticket priority (low, medium, high, urgent)
    - `status`: Ticket status (open, in_progress, resolved, closed)
    - `category`: Issue category
    - `resolution_time_hours`: Time to resolution in hours

## Data Privacy

- Sample data files are excluded from version control (see `.gitignore`)
- Ensure all production data exports are properly anonymized before sharing
- Never commit sensitive customer information to the repository

