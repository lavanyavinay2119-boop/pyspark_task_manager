"""Data Processing Module for PySpark"""

from pyspark.sql import SparkSession
from pyspark.sql.functions import col, avg, count, max, min


class DataProcessor:
    """Handles data processing operations using PySpark"""

    def __init__(self, app_name: str = "DataProcessor"):
        """Initialize Spark session"""
        self.spark = SparkSession.builder \
            .appName(app_name) \
            .getOrCreate()
        self.df = None

    def load_csv(self, file_path: str):
        """Load CSV file into a Spark DataFrame"""
        self.df = self.spark.read.csv(file_path, header=True, inferSchema=True)
        return self

    def show_data(self, num_rows: int = 5):
        """Display sample data"""
        if self.df is not None:
            self.df.show(num_rows)
        return self

    def get_schema(self):
        """Print schema information"""
        if self.df is not None:
            self.df.printSchema()
        return self

    def filter_data(self, column, value):
        """Filter data by column value"""
        if self.df is not None:
            self.df = self.df.filter(col(column) == value)
        return self

    def get_count(self):
        """Get row count"""
        if self.df is not None:
            return self.df.count()
        return 0

    def get_summary_stats(self, numeric_columns):
        """Get summary statistics"""
        if self.df is not None:
            from pyspark.sql.functions import avg, min, max, count
            result = self.df.agg(
                avg(numeric_columns[0]).alias("avg_" + numeric_columns[0]),
                min(numeric_columns[0]).alias("min_" + numeric_columns[0]),
                max(numeric_columns[0]).alias("max_" + numeric_columns[0]),
                count(numeric_columns[0]).alias("count_" + numeric_columns[0])
            )
            return result
        return None

    def save_parquet(self, output_path):
        """Save DataFrame as Parquet"""
        if self.df is not None:
            self.df.write.parquet(output_path, mode="overwrite")
        return self

    def save_csv(self, output_path):
        """Save DataFrame as CSV"""
        if self.df is not None:
            self.df.coalesce(1).write.csv(output_path, header=True, mode="overwrite")
        return self

    def stop(self):
        """Stop Spark session"""
        self.spark.stop()
