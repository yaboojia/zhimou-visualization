from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, scoped_session
from config import DATABASE_URL
from datetime import datetime
import os
import csv

engine = None
Session = None
DB_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'data')


def init_db(app=None):
    global engine, Session
    engine = create_engine(DATABASE_URL, echo=False)
    Session = scoped_session(sessionmaker(bind=engine))

    from app import models
    from app.models import Base
    Base.metadata.create_all(engine)

    _auto_load_sample_data()


def get_session():
    return Session()


def _parse_val(value, col_name):
    """Parse a CSV string value to the correct Python type."""
    if value is None or value == '':
        return None
    # DateTime columns
    if 'time' in col_name or 'date' in col_name:
        try:
            return datetime.strptime(value, '%Y-%m-%d %H:%M:%S')
        except ValueError:
            try:
                return datetime.strptime(value, '%Y-%m-%d')
            except ValueError:
                return None
    # Integer columns
    if col_name in ('id', 'category_id', 'parent_id', 'user_id', 'order_id',
                     'product_id', 'region_id', 'level', 'status', 'gender',
                     'stock', 'quantity'):
        try:
            return int(value)
        except (ValueError, TypeError):
            return 0
    # Float columns
    if col_name in ('price', 'total_amount', 'pay_amount', 'unit_price', 'subtotal'):
        try:
            return float(value)
        except (ValueError, TypeError):
            return 0.0
    return value


def _auto_load_sample_data():
    session = get_session()
    try:
        from app.models import Category, Product, User, Region, Order, SaleRecord

        models_map = [
            ('category.csv', Category),
            ('product.csv', Product),
            ('user.csv', User),
            ('region.csv', Region),
            ('orders.csv', Order),
            ('sale_record.csv', SaleRecord),
        ]

        for filename, model in models_map:
            if session.query(model).count() > 0:
                continue
            filepath = os.path.join(DB_DIR, 'sample', filename)
            if not os.path.exists(filepath):
                continue
            with open(filepath, 'r', encoding='utf-8') as f:
                reader = csv.DictReader(f)
                batch = []
                for row in reader:
                    obj = model()
                    for col in reader.fieldnames:
                        setattr(obj, col, _parse_val(row.get(col, None), col))
                    batch.append(obj)
                session.add_all(batch)
            print(f'Loaded {filename} -> {len(batch)} rows into {model.__tablename__}')
        session.commit()
        print('All sample data loaded successfully')
    except Exception as e:
        session.rollback()
        print(f'Auto-load failed: {e}')
        import traceback
        traceback.print_exc()
    finally:
        session.close()
