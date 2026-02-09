# PySpark Data Processing Project

A small, practical PySpark project demonstrating data loading, processing, filtering, and analysis using Apache Spark.

## Features

- **Load Data**: Read CSV files into Spark DataFrames
- **Filter Data**: Filter records by column values
- **Summary Statistics**: Calculate aggregate statistics
- **Data Export**: Save results as Parquet or CSV formats
- **Schema Inspection**: View DataFrame structure and types

## Project Structure

```
├── src/
│   ├── main.py              # Main application and demo
│   ├── data_processor.py    # DataProcessor class for Spark operations
│   └── generate_data.py     # Sample data generation script
├── data/
│   └── sample_data.csv      # Sample employee data
├── requirements.txt         # Project dependencies
└── README.md               # This file
```

## Installation

1. Ensure you have Python 3.8+ installed
2. Install Java (required for Spark):
   - Download from https://www.java.com or use a package manager
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Running the Demo

```bash
cd src
python main.py
```

This will:
- Load sample employee data
- Display schema and sample records
- Filter by department
- Generate summary statistics
- Export results as Parquet format

### Generating Sample Data

```bash
cd src
python generate_data.py
```

This creates `data/sample_data.csv` with sample employee records.

## Project Details

- **Language**: Python 3.8+
- **Framework**: Apache Spark 3.5.0
- **Data Format**: CSV (input), Parquet/CSV (output)

## Requirements

- Apache Spark 3.5.0+
- Python 3.8+
- Java 8 or later
- pyspark==3.5.0
- pandas==2.0.3

## License

MIT
