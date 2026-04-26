from app.database import get_session
from app.models import Order, SaleRecord, Product, Category, User, Region
from sqlalchemy import func, text
from datetime import datetime, timedelta


class AnalysisService:

    def __init__(self):
        self.session = get_session()

    # ===== Sales Dashboard =====
    def get_dashboard_kpi(self):
        today = datetime.now().date()
        yesterday = today - timedelta(days=1)

        today_s = today.strftime('%Y-%m-%d')
        yesterday_s = yesterday.strftime('%Y-%m-%d')

        # Today
        today_orders = self.session.query(Order).filter(
            func.substr(Order.create_time, 1, 10) == today_s,
            Order.status >= 1
        ).all()
        today_sales = sum(o.pay_amount or 0 for o in today_orders)
        today_count = len(today_orders)
        today_users = len(set(o.user_id for o in today_orders))
        today_avg = round(today_sales / today_count, 2) if today_count > 0 else 0

        # Yesterday
        yesterday_orders = self.session.query(Order).filter(
            func.substr(Order.create_time, 1, 10) == yesterday_s,
            Order.status >= 1
        ).all()
        yesterday_sales = sum(o.pay_amount or 0 for o in yesterday_orders)
        sales_change = round((today_sales - yesterday_sales) / yesterday_sales * 100, 1) \
            if yesterday_sales > 0 else 0

        return {
            'today_sales': round(today_sales, 2),
            'today_orders': today_count,
            'today_users': today_users,
            'avg_order': today_avg,
            'sales_change': sales_change,
        }

    def get_trend_30_days(self):
        result = []
        for i in range(29, -1, -1):
            d = (datetime.now() - timedelta(days=i)).strftime('%Y-%m-%d')
            orders = self.session.query(Order).filter(
                func.substr(Order.create_time, 1, 10) == d,
                Order.status >= 1
            ).all()
            result.append({
                'date': d[5:],  # MM-DD
                'sales': round(sum(o.pay_amount or 0 for o in orders), 2),
                'orders': len(orders),
            })
        return result

    def get_category_pie(self):
        records = self.session.query(
            Category.name,
            func.coalesce(func.sum(SaleRecord.subtotal), 0).label('total')
        ).join(Product, SaleRecord.product_id == Product.id)\
         .join(Category, Product.category_id == Category.id)\
         .group_by(Category.name).all()

        return [{'name': r[0], 'value': round(float(r[1]), 2)} for r in records if r[1]]

    # ===== Product Analysis =====
    def get_product_rank(self, top_n=10, category_id=None, start_date=None, end_date=None):
        q = self.session.query(
            Product.id, Product.name,
            func.coalesce(func.sum(SaleRecord.subtotal), 0).label('total'),
            func.coalesce(func.sum(SaleRecord.quantity), 0).label('qty')
        ).join(SaleRecord)

        if category_id:
            q = q.filter(Product.category_id == category_id)
        if start_date:
            q = q.filter(func.substr(SaleRecord.create_time, 1, 10) >= start_date)
        if end_date:
            q = q.filter(func.substr(SaleRecord.create_time, 1, 10) <= end_date)

        rows = q.group_by(Product.id).order_by(text('total DESC')).limit(top_n).all()

        return [{
            'id': r[0], 'name': r[1],
            'sales': round(float(r[2]), 2),
            'quantity': int(r[3])
        } for r in rows]

    def get_product_trend(self, product_id, months=12):
        records = self.session.query(
            func.strftime('%Y-%m', SaleRecord.create_time).label('month'),
            func.coalesce(func.sum(SaleRecord.subtotal), 0).label('total')
        ).filter(SaleRecord.product_id == product_id)\
         .group_by(text('month')).order_by(text('month')).all()

        month_map = {r[0]: round(float(r[1]), 2) for r in records}

        result = []
        for i in range(months - 1, -1, -1):
            d = datetime.now().replace(day=1) - timedelta(days=i * 31)
            m = d.strftime('%Y-%m')
            result.append({'month': m, 'sales': month_map.get(m, 0)})
        return result

    # ===== Region Analysis =====
    def get_region_distribution(self):
        records = self.session.query(
            Region.name, Region.code,
            func.coalesce(func.sum(Order.pay_amount), 0).label('total'),
            func.count(Order.id).label('cnt')
        ).join(Order, Order.region_id == Region.id)\
         .filter(Region.level == 1, Order.status >= 1)\
         .group_by(Region.id).all()

        return [{
            'name': r[0], 'code': r[1],
            'sales': round(float(r[2]), 2),
            'orders': int(r[3])
        } for r in records]

    # ===== User Analysis =====
    def get_user_frequency(self):
        records = self.session.query(
            Order.user_id,
            func.count(Order.id).label('cnt')
        ).filter(Order.status >= 1)\
         .group_by(Order.user_id).all()

        buckets = {'1次': 0, '2-3次': 0, '4-6次': 0, '7-10次': 0, '10次以上': 0}
        for r in records:
            cnt = r[1]
            if cnt <= 1: buckets['1次'] += 1
            elif cnt <= 3: buckets['2-3次'] += 1
            elif cnt <= 6: buckets['4-6次'] += 1
            elif cnt <= 10: buckets['7-10次'] += 1
            else: buckets['10次以上'] += 1
        return [{'name': k, 'value': v} for k, v in buckets.items()]

    def get_user_rfm(self):
        records = self.session.query(
            Order.user_id,
            func.max(Order.create_time).label('last_order'),
            func.count(Order.id).label('freq'),
            func.coalesce(func.sum(Order.pay_amount), 0).label('monetary')
        ).filter(Order.status >= 1)\
         .group_by(Order.user_id).all()

        now = datetime.now()
        return [{
            'user_id': r[0],
            'recency': int((now - r[1]).days) if r[1] else 999,
            'frequency': int(r[2]),
            'monetary': round(float(r[3]), 2)
        } for r in records]

    def get_user_type_ratio(self):
        records = self.session.query(
            Order.user_id,
            func.count(Order.id).label('cnt'),
            func.coalesce(func.sum(Order.pay_amount), 0).label('total')
        ).filter(Order.status >= 1)\
         .group_by(Order.user_id).all()

        new_sales = sum(r[2] for r in records if r[1] <= 1)
        old_sales = sum(r[2] for r in records if r[1] > 1)

        return [
            {'name': '新用户', 'value': round(float(new_sales), 2)},
            {'name': '老用户', 'value': round(float(old_sales), 2)},
        ]

    def get_monthly_repurchase(self, months=12):
        result = []
        for i in range(months - 1, -1, -1):
            d = datetime.now().replace(day=1) - timedelta(days=i * 31)
            m = d.strftime('%Y-%m')
            month_start = m + '-01'
            if d.month == 12:
                month_end = str(d.year + 1) + '-01-01'
            else:
                month_end = f'{d.year}-{d.month+1:02d}-01'

            buyers = self.session.query(Order.user_id).filter(
                func.substr(Order.create_time, 1, 10) >= month_start,
                func.substr(Order.create_time, 1, 10) < month_end,
                Order.status >= 1
            ).distinct().all()
            buyer_ids = [b[0] for b in buyers]
            total = len(buyer_ids)
            if total == 0:
                result.append({'month': m, 'rate': 0})
                continue

            repeats = self.session.query(
                Order.user_id, func.count(Order.id).label('cnt')
            ).filter(
                Order.user_id.in_(buyer_ids),
                func.substr(Order.create_time, 1, 10) >= month_start,
                func.substr(Order.create_time, 1, 10) < month_end,
                Order.status >= 1
            ).group_by(Order.user_id).having(func.count(Order.id) > 1).count()

            result.append({
                'month': m,
                'rate': round(repeats / total * 100, 1)
            })
        return result

    # ===== Time Trend =====
    def get_trend_by_granularity(self, granularity='month', months=12):
        result = []
        for i in range(months - 1, -1, -1):
            d = datetime.now().replace(day=1) - timedelta(days=i * 31)
            m = d.strftime('%Y-%m')
            month_start = m + '-01'
            if d.month == 12:
                month_end = str(d.year + 1) + '-01-01'
            else:
                month_end = f'{d.year}-{d.month+1:02d}-01'

            orders = self.session.query(
                func.coalesce(func.sum(Order.pay_amount), 0).label('sales'),
                func.count(Order.id).label('cnt')
            ).filter(
                func.substr(Order.create_time, 1, 10) >= month_start,
                func.substr(Order.create_time, 1, 10) < month_end,
                Order.status >= 1
            ).first()

            result.append({
                'label': m if granularity == 'month' else f'{d.year}Q{(d.month-1)//3+1}',
                'sales': round(float(orders[0] or 0), 2),
                'orders': int(orders[1] or 0),
            })
        return result

    def get_yoy_comparison(self, months=12):
        result = []
        for i in range(months - 1, -1, -1):
            d = datetime.now().replace(day=1) - timedelta(days=i * 31)
            m = d.strftime('%Y-%m')
            last_year_d = d.replace(year=d.year - 1)
            last_year_m = last_year_d.strftime('%Y-%m')

            month_start = m + '-01'
            ly_month_start = last_year_m + '-01'
            if d.month == 12:
                month_end = str(d.year + 1) + '-01-01'
                ly_month_end = str(last_year_d.year + 1) + '-01-01'
            else:
                month_end = f'{d.year}-{d.month+1:02d}-01'
                ly_month_end = f'{last_year_d.year}-{last_year_d.month+1:02d}-01'

            curr = self.session.query(func.coalesce(func.sum(Order.pay_amount), 0)).filter(
                func.substr(Order.create_time, 1, 10) >= month_start,
                func.substr(Order.create_time, 1, 10) < month_end,
                Order.status >= 1
            ).scalar() or 0
            prev = self.session.query(func.coalesce(func.sum(Order.pay_amount), 0)).filter(
                func.substr(Order.create_time, 1, 10) >= ly_month_start,
                func.substr(Order.create_time, 1, 10) < ly_month_end,
                Order.status >= 1
            ).scalar() or 0

            result.append({
                'month': f'{d.month}月',
                'current': round(float(curr), 2),
                'previous': round(float(prev), 2),
                'yoy': round((curr - prev) / prev * 100, 1) if prev > 0 else 0,
            })
        return result

    def get_category_trend(self, months=12):
        result = []
        for i in range(months - 1, -1, -1):
            d = datetime.now().replace(day=1) - timedelta(days=i * 31)
            m = d.strftime('%Y-%m')
            month_start = m + '-01'
            if d.month == 12:
                month_end = str(d.year + 1) + '-01-01'
            else:
                month_end = f'{d.year}-{d.month+1:02d}-01'

            records = self.session.query(
                Category.name,
                func.coalesce(func.sum(SaleRecord.subtotal), 0).label('total')
            ).join(Product).join(Category).join(Order).filter(
                func.substr(Order.create_time, 1, 10) >= month_start,
                func.substr(Order.create_time, 1, 10) < month_end,
                Order.status >= 1
            ).group_by(Category.name).all()

            entry = {'month': m}
            for r in records:
                entry[r[0]] = round(float(r[1] or 0), 2)
            result.append(entry)
        return result

    def close(self):
        self.session.close()
