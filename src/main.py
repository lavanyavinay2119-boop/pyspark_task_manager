"""Main PySpark Application"""

import sys
from pathlib import Path
from data_processor import DataProcessor


def demonstrate_pyspark():
    """Demonstrate PySpark data processing capabilities"""
    
    # Initialize processor
    processor = DataProcessor("DemoProcessor")
    
    print("=" * 60)
    print("PySpark Data Processing Demo")
    print("=" * 60)
    
    # Get sample data path
    current_dir = Path(__file__).parent.parent
    data_file = current_dir / "data" / "sample_data.csv"
    
    if not data_file.exists():
        print(f"\nError: Sample data file not found at {data_file}")
        print("Please generate sample data first.")
        processor.stop()
        return
    
    try:
        # Load and display data
        print(f"\n1. Loading data from: {data_file}")
        processor.load_csv(str(data_file))
        
        print(f"\n2. Data Schema:")
        processor.get_schema()
        
        print(f"\n3. Sample Data (first 5 rows):")
        processor.show_data(5)
        
        print(f"\n4. Total Records: {processor.get_count()}")
        
        # Filter by department
        print(f"\n5. Filtering data for Sales department:")
        sales_processor = DataProcessor("SalesProcessor")
        sales_processor.load_csv(str(data_file))
        sales_processor.filter_data("Department", "Sales")
        sales_processor.show_data()
        
        print(f"\n6. Summary Statistics:")
        processor.load_csv(str(data_file))
        stats = processor.get_summary_stats(["Salary"])
        if stats:
            stats.show()
        
        # Save output
        output_parquet = current_dir / "data" / "output_parquet"
        print(f"\n7. Saving processed data as Parquet to: {output_parquet}")
        processor.save_parquet(str(output_parquet))
        
        print("\n[SUCCESS] Demo completed successfully!")
        
    except Exception as e:
        print(f"\n[ERROR] Error during processing: {e}")
    finally:
        processor.stop()


def main():
    """Run the PySpark demonstration"""
    demonstrate_pyspark()


if __name__ == "__main__":
    main()