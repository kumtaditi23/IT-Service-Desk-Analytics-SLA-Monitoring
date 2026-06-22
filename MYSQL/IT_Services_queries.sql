use it_services_analysis;
select count(*) from event_log;

SELECT
    COUNT(*) AS Total_Incidents,
    SUM(CASE WHEN made_sla = 'TRUE' THEN 1 ELSE 0 END) AS SLA_Met,
    SUM(CASE WHEN made_sla = 'FALSE' THEN 1 ELSE 0 END) AS SLA_Breached,
    ROUND(
        SUM(CASE WHEN made_sla = 'TRUE' THEN 1 ELSE 0 END) * 100.0 /
        COUNT(*), 2
    ) AS SLA_Compliance_Percent
FROM event_log;

SELECT
    incident_state,
    COUNT(*) AS Ticket_Count
FROM event_log
GROUP BY incident_state
ORDER BY Ticket_Count DESC;

SELECT
    priority,
    COUNT(*) AS Total_Tickets,
    SUM(CASE WHEN made_sla='FALSE' THEN 1 ELSE 0 END) AS SLA_Breaches,
    ROUND(
        SUM(CASE WHEN made_sla='FALSE' THEN 1 ELSE 0 END)*100.0/
        COUNT(*),2
    ) AS SLA_Breach_Percent
FROM event_log
GROUP BY priority
ORDER BY SLA_Breach_Percent DESC;

SELECT
    assignment_group,
    COUNT(*) AS Total_Tickets
FROM event_log
GROUP BY assignment_group
ORDER BY Total_Tickets DESC
LIMIT 10;

SELECT
    reassignment_count,
    COUNT(*) AS Total_Tickets,
    ROUND(
        SUM(CASE WHEN made_sla='FALSE' THEN 1 ELSE 0 END)*100.0/
        COUNT(*),2
    ) AS SLA_Breach_Percent
FROM event_log
GROUP BY reassignment_count
ORDER BY reassignment_count;

SELECT
    priority,
    assignment_group,
    COUNT(*) AS Total_Tickets,
    ROUND(
        SUM(CASE WHEN made_sla='FALSE' THEN 1 ELSE 0 END)*100.0/
        COUNT(*),2
    ) AS SLA_Breach_Percent
FROM event_log
GROUP BY priority, assignment_group
HAVING COUNT(*) > 100
ORDER BY SLA_Breach_Percent DESC;

SELECT category,
       COUNT(*) AS ticket_count
FROM event_log
GROUP BY category
ORDER BY ticket_count DESC
LIMIT 10;

SELECT
    CASE
        WHEN reopen_count = 0 THEN 'Not Reopened'
        ELSE 'Reopened'
    END AS Ticket_Status,
    COUNT(*) AS Total_Tickets
FROM event_log
GROUP BY Ticket_Status;