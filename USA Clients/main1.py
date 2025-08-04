import pandas as pd

# Re-create Demo Excel File 1: Appointment Log Automation
appointments_data = pd.DataFrame({
    'Patient Name': ['John Doe', 'Alice Smith', 'Bob Johnson', 'Emily Davis', 'Michael Brown'],
    'Appointment Date': pd.date_range(start='2025-08-01', periods=5, freq='D'),
    'Doctor': ['Dr. Adams', 'Dr. Baker', 'Dr. Adams', 'Dr. Clark', 'Dr. Baker'],
    'Status': ['Completed', 'Pending', 'Completed', 'Completed', 'Cancelled']
})

appointments_data.to_excel('/mnt/data/clinic_appointment_log.xlsx', index=False)

# 
