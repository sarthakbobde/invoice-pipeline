import duckdb

con = duckdb.connect()

paid_invoices = con.sql(
    """
    SELECT COUNT(*) AS paid_invoices 
    FROM read_csv('D:\\Developement\\Data\\reconciled_invoices.csv')
    WHERE status = 'paid'
    """
)

paid_invoices.show()

vendor_total = con.sql(
    """
    SELECT vendor_id, 
        strftime(invoice_date, '%Y-%m') AS month, 
        COUNT(*) AS invoices, 
        SUM(amount) AS total 
    FROM read_csv('D:\\Developement\\Data\\reconciled_invoices.csv')
    WHERE status = 'paid'
    GROUP BY vendor_id, month
    ORDER BY vendor_id, month
    """
)

vendor_total.show()

running_vendor_total = con.sql(
    """
    WITH monthly as (SELECT vendor_id, 
        strftime(invoice_date, '%Y-%m') AS month, 
        COUNT(*) AS invoices, 
        SUM(amount) AS total 
    FROM read_csv('D:\\Developement\\Data\\reconciled_invoices.csv')
    WHERE status = 'paid'
    GROUP BY vendor_id, month
    )
    
    SELECT vendor_id, 
        month, 
        invoices,
        total,
        SUM(total) OVER (PARTITION BY vendor_id ORDER BY month) AS running_total,
        total - LAG(total) OVER (PARTITION BY vendor_id ORDER BY month) AS change
    FROM monthly
    ORDER BY vendor_id, month
    """   
)

running_vendor_total.show()

best_month = con.sql(
    """
    WITH monthly as (SELECT vendor_id, 
        strftime(invoice_date, '%Y-%m') AS month, 
        COUNT(*) AS invoices, 
        SUM(amount) AS total 
    FROM read_csv('D:\\Developement\\Data\\reconciled_invoices.csv')
    WHERE status = 'paid'
    GROUP BY vendor_id, month
    ),
    
    ranked AS (
        SELECT vendor_id,
            month,
            invoices,
            total,
            ROW_NUMBER() OVER (PARTITION BY vendor_id ORDER BY total DESC) AS rn
        FROM monthly
    )
    
    SELECT vendor_id, 
        month, 
        invoices,
        total
    FROM ranked
    WHERE rn = 1
    ORDER BY vendor_id
    """   
)

best_month.show()