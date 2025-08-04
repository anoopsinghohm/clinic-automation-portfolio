//  Re-create Demo Excel File 2: Billing Summary Automation
billing_data = pd.DataFrame({
    'Invoice No': [101, 102, 103, 104, 105],
    'Patient Name': ['John Doe', 'Alice Smith', 'Bob Johnson', 'Emily Davis', 'Michael Brown'],
    'Service': ['Consultation', 'X-Ray', 'Blood Test', 'Consultation', 'MRI'],
    'Amount': [100, 150, 50, 100, 500],
    'Paid': ['Yes', 'No', 'Yes', 'Yes', 'No']
})

billing_data.to_excel('/mnt/data/clinic_billing_log.xlsx', index=False)