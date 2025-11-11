-- Customer Support Ticket Trends Analysis
-- Analyzes 1M+ rows of customer support ticket data from Snowflake
-- Identifies patterns in ticket volume, resolution times, and customer behavior

-- Overall ticket volume trends by month
SELECT 
    DATE_TRUNC('month', created_at) AS month,
    COUNT(*) AS ticket_count,
    COUNT(DISTINCT customer_id) AS unique_customers,
    AVG(resolution_time_hours) AS avg_resolution_time,
    COUNT(CASE WHEN status = 'resolved' THEN 1 END) AS resolved_count
FROM support_tickets
WHERE created_at >= DATEADD('year', -1, CURRENT_DATE())
GROUP BY month
ORDER BY month DESC;

-- Customer segmentation by ticket behavior
WITH customer_metrics AS (
    SELECT 
        customer_id,
        COUNT(*) AS total_tickets,
        AVG(resolution_time_hours) AS avg_resolution_time,
        COUNT(CASE WHEN priority = 'high' OR priority = 'urgent' THEN 1 END) AS high_priority_count,
        COUNT(CASE WHEN status = 'resolved' THEN 1 END) AS resolved_tickets,
        MAX(created_at) AS last_ticket_date
    FROM support_tickets
    WHERE created_at >= DATEADD('year', -1, CURRENT_DATE())
    GROUP BY customer_id
)
SELECT 
    customer_id,
    total_tickets,
    avg_resolution_time,
    high_priority_count,
    resolved_tickets,
    DATEDIFF('day', last_ticket_date, CURRENT_DATE()) AS days_since_last_ticket,
    CASE 
        WHEN total_tickets >= 10 AND avg_resolution_time > 48 THEN 'High Volume, Slow Resolution'
        WHEN total_tickets >= 10 AND avg_resolution_time <= 24 THEN 'High Volume, Fast Resolution'
        WHEN total_tickets < 5 AND avg_resolution_time > 72 THEN 'Low Volume, Slow Resolution'
        WHEN total_tickets < 5 AND avg_resolution_time <= 24 THEN 'Low Volume, Fast Resolution'
        ELSE 'Moderate'
    END AS customer_segment
FROM customer_metrics
ORDER BY total_tickets DESC;

-- Ticket category and priority distribution
SELECT 
    category,
    priority,
    COUNT(*) AS ticket_count,
    AVG(resolution_time_hours) AS avg_resolution_time,
    COUNT(CASE WHEN status = 'resolved' THEN 1 END) * 100.0 / COUNT(*) AS resolution_rate
FROM support_tickets
WHERE created_at >= DATEADD('month', -6, CURRENT_DATE())
GROUP BY category, priority
ORDER BY ticket_count DESC;

-- Top issues by category
SELECT 
    category,
    issue_description,
    COUNT(*) AS occurrence_count,
    AVG(resolution_time_hours) AS avg_resolution_time
FROM support_tickets
WHERE created_at >= DATEADD('month', -3, CURRENT_DATE())
GROUP BY category, issue_description
HAVING COUNT(*) >= 10
ORDER BY occurrence_count DESC
LIMIT 50;

