"""Generate Sample Data CSV"""

import csv
from pathlib import Path


def generate_sample_data():
    """Generate sample employee data CSV"""
    
    data = [
        ["Employee_ID", "Name", "Department", "Salary", "Years"],
        ["E001", "Alice Johnson", "Sales", "75000", "3"],
        ["E002", "Bob Smith", "IT", "85000", "5"],
        ["E003", "Carol Davis", "HR", "65000", "2"],
        ["E004", "David Wilson", "Sales", "70000", "1"],
        ["E005", "Emma Brown", "IT", "90000", "7"],
        ["E006", "Frank Miller", "Finance", "80000", "4"],
        ["E007", "Grace Lee", "Sales", "78000", "6"],
        ["E008", "Henry Taylor", "IT", "88000", "4"],
        ["E009", "Iris Chen", "HR", "68000", "3"],
        ["E010", "Jack White", "Finance", "82000", "5"],
    ]
    
    output_path = Path(__file__).parent.parent / "data" / "sample_data.csv"
    
    with open(output_path, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(data)
    
    print(f"✓ Sample data generated at: {output_path}")
    return output_path


if __name__ == "__main__":
    generate_sample_data()
