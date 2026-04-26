import csv
import os
from datetime import datetime


class DataCollector:
    """Data collection service for importing CSV data."""

    def __init__(self, data_dir=None):
        if data_dir is None:
            data_dir = os.path.join(
                os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
                'data', 'sample'
            )
        self.data_dir = data_dir

    def load_csv(self, filename):
        """Load data from a CSV file."""
        filepath = os.path.join(self.data_dir, filename)
        if not os.path.exists(filepath):
            raise FileNotFoundError(f'Data file not found: {filepath}')

        rows = []
        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for row in reader:
                rows.append(dict(row))
        return rows

    def load_all_data(self):
        """Load all sample data files."""
        return {
            'category': self.load_csv('category.csv'),
            'product': self.load_csv('product.csv'),
            'user': self.load_csv('user.csv'),
            'region': self.load_csv('region.csv'),
            'orders': self.load_csv('orders.csv'),
            'sale_record': self.load_csv('sale_record.csv'),
        }

    def validate_csv(self, filename, required_columns):
        """Validate that a CSV file contains required columns."""
        filepath = os.path.join(self.data_dir, filename)
        if not os.path.exists(filepath):
            return False, f'File not found: {filename}'

        with open(filepath, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            headers = reader.fieldnames
            missing = [c for c in required_columns if c not in headers]
            if missing:
                return False, f'Missing columns in {filename}: {missing}'

        return True, 'OK'

    def validate_all(self):
        """Validate all data files."""
        checks = {
            'category.csv': ['id', 'name'],
            'product.csv': ['id', 'name', 'category_id', 'price'],
            'user.csv': ['id', 'username'],
            'region.csv': ['id', 'name', 'code', 'level'],
            'orders.csv': ['id', 'order_no', 'user_id', 'total_amount'],
            'sale_record.csv': ['id', 'order_id', 'product_id', 'quantity', 'subtotal'],
        }
        results = {}
        for filename, cols in checks.items():
            ok, msg = self.validate_csv(filename, cols)
            results[filename] = {'valid': ok, 'message': msg}
        return results
