import duckdb

con = duckdb.connect()

count_all = con.sql(
    """
    SELECT COUNT(*) AS total_count 
    FROM read_csv('D:\\Developement\\Data\\raw_invoices.csv')
    """
)

count_all.show()

distinct_invoices = con.sql(
    """
    SELECT COUNT(DISTINCT(invoice_no)) AS distinct_invoices
    FROM read_csv('D:\\Developement\\Data\\raw_invoices.csv')
    """
)

distinct_invoices.show()

more_than_once = con.sql(
    """
    SELECT invoice_no, COUNT(*) AS occurance
    FROM read_csv('D:\\Developement\\Data\\raw_invoices.csv')
    GROUP BY invoice_no
    HAVING occurance > 1
    """
)

more_than_once.show()

latest_version = con.sql("""
    WITH ranked AS (
        SELECT *,
            ROW_NUMBER() OVER (
                PARTITION BY invoice_no
                ORDER BY loaded_at DESC
            ) AS rn
        FROM read_csv('D:\\Developement\\Data\\raw_invoices.csv')
    )
    SELECT * FROM ranked WHERE rn = 1
""")

latest_version.show()   

vendor_invoice = con.sql("""
    WITH ranked AS (
        SELECT *,
            ROW_NUMBER() OVER (
                PARTITION BY invoice_no
                ORDER BY loaded_at DESC
            ) AS rn
        FROM read_csv('D:\\Developement\\Data\\raw_invoices.csv')
    ),
    latest AS (
        SELECT * FROM ranked WHERE rn = 1
    )
    
    SELECT T2.vendor_name, COUNT(T1.invoice_no) AS total_invoices
    FROM latest T1
    LEFT JOIN read_csv('D:\\Developement\\Data\\vendors.csv') T2
    ON T1.vendor_id = T2.vendor_id
    GROUP BY T2.vendor_name
    ORDER BY total_invoices DESC
""")

vendor_invoice.show()   