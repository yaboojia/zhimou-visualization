#!/usr/bin/env python3
"""Generate simulated e-commerce sales data for the ZhiMou system.
Generates CSV files that can be imported into the database."""

import csv
import os
import random
from datetime import datetime, timedelta

OUT_DIR = os.path.join(os.path.dirname(__file__), 'sample')
random.seed(42)

CATEGORIES = [
    (1, '电子产品', 0),
    (2, '服装鞋帽', 0),
    (3, '食品饮料', 0),
    (4, '家居用品', 0),
    (5, '美妆个护', 0),
]

PRODUCTS = [
    (1, 'iPhone 15 Pro', 1, 8999.00, 520),
    (2, '华为Mate 60 Pro', 1, 6999.00, 380),
    (3, 'MacBook Air M3', 1, 9499.00, 200),
    (4, '小米14 Pro', 1, 4999.00, 650),
    (5, 'Sony WH-1000XM5耳机', 1, 2499.00, 800),
    (6, 'Nike Air Max 270', 2, 899.00, 1200),
    (7, 'Adidas Ultraboost', 2, 1099.00, 950),
    (8, '优衣库轻薄羽绒服', 2, 599.00, 2000),
    (9, 'Levi\'s 501牛仔裤', 2, 699.00, 1500),
    (10, '茅台飞天53度', 3, 1499.00, 300),
    (11, '三只松鼠坚果礼盒', 3, 129.00, 5000),
    (12, '伊利纯牛奶24盒装', 3, 68.00, 8000),
    (13, '星巴克咖啡豆', 3, 198.00, 2000),
    (14, '戴森V15吸尘器', 4, 4990.00, 350),
    (15, '小米空气净化器', 4, 899.00, 1200),
    (16, '无印良品四件套', 4, 599.00, 1800),
    (17, '宜家书桌', 4, 799.00, 900),
    (18, '海蓝之谜面霜60ml', 5, 2680.00, 260),
    (19, 'SK-II神仙水230ml', 5, 1590.00, 400),
    (20, '兰蔻小黑瓶精华', 5, 1080.00, 550),
]

REGIONS = [
    (1, '广东省', '440000', 0, 1),
    (2, '浙江省', '330000', 0, 1),
    (3, '江苏省', '320000', 0, 1),
    (4, '北京市', '110000', 0, 1),
    (5, '上海市', '310000', 0, 1),
    (6, '山东省', '370000', 0, 1),
    (7, '河南省', '410000', 0, 1),
    (8, '四川省', '510000', 0, 1),
    (9, '湖北省', '420000', 0, 1),
    (10, '福建省', '350000', 0, 1),
    (11, '广州市', '440100', 1, 2),
    (12, '深圳市', '440300', 1, 2),
    (13, '杭州市', '330100', 2, 2),
    (14, '南京市', '320100', 3, 2),
    (15, '成都市', '510100', 8, 2),
]

USERS = []
first_names = ['张', '李', '王', '赵', '陈', '刘', '黄', '周', '吴', '郑',
               '孙', '钱', '朱', '马', '胡', '林', '郭', '何', '高', '罗']
second_names = ['伟', '芳', '娜', '秀英', '敏', '静', '丽', '强', '磊', '洋',
                '勇', '军', '杰', '娟', '涛', '明', '超', '平', '辉', '玲']
cities = ['北京', '上海', '广州', '深圳', '杭州', '南京', '成都', '武汉']

for i in range(1, 101):
    name = random.choice(first_names) + random.choice(second_names)
    if random.random() > 0.5:
        name += random.choice(second_names)
    USERS.append((
        i,
        f'user_{i:04d}',
        f'138{random.randint(10000000, 99999999)}',
        f'user{i}@example.com',
        random.randint(0, 2),
        random.choice(cities),
        f'2024-{random.randint(1,12):02d}-{random.randint(1,28):02d} {random.randint(8,22):02d}:{random.randint(0,59):02d}:00'
    ))

ORDERS = []
SALE_RECORDS = []
statuses = [0, 1, 1, 1, 2, 3, 3, 3, 3, 4]  # weighted toward completed
sale_id = 0

for order_id in range(1, 2001):
    user_id = random.randint(1, 100)
    region_id = random.randint(1, 15)
    day_offset = random.randint(0, 720)
    order_date = datetime(2024, 1, 1) + timedelta(days=day_offset)
    status = random.choice(statuses)

    num_items = random.choices([1, 2, 3, 4], weights=[50, 30, 15, 5])[0]
    product_ids = random.sample(range(1, 21), num_items)
    total = 0.0
    for pid in product_ids:
        p = PRODUCTS[pid - 1]
        qty = random.randint(1, 3)
        price = p[3] * random.uniform(0.85, 1.0)
        subtotal = round(price * qty, 2)
        total += subtotal
        sale_id += 1
        SALE_RECORDS.append((
            sale_id, order_id, pid, qty, round(price, 2), subtotal,
            order_date.strftime('%Y-%m-%d %H:%M:%S')
        ))

    total = round(total, 2)
    pay_time = ''
    if status >= 1:
        pay_dt = order_date + timedelta(minutes=random.randint(1, 120))
        pay_time = pay_dt.strftime('%Y-%m-%d %H:%M:%S')

    ORDERS.append((
        order_id,
        f'ORD{order_date.strftime("%Y%m%d")}{order_id:05d}',
        user_id, total, total if status >= 1 else 0.0,
        status, region_id,
        order_date.strftime('%Y-%m-%d %H:%M:%S'),
        pay_time
    ))


def write_csv(filename, headers, rows):
    path = os.path.join(OUT_DIR, filename)
    with open(path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f)
        w.writerow(headers)
        w.writerows(rows)
    print(f'  {filename}: {len(rows)} rows')


def main():
    os.makedirs(OUT_DIR, exist_ok=True)
    now = datetime.now().strftime('%Y-%m-%d %H:%M:%S')

    write_csv('category.csv',
              ['id', 'name', 'parent_id', 'create_time', 'update_time'],
              [(c[0], c[1], c[2], now, now) for c in CATEGORIES])

    write_csv('product.csv',
              ['id', 'name', 'category_id', 'price', 'stock', 'status',
               'create_time', 'update_time'],
              [(p[0], p[1], p[2], p[3], p[4], 1, now, now) for p in PRODUCTS])

    write_csv('user.csv',
              ['id', 'username', 'phone', 'email', 'gender', 'city', 'register_time'],
              USERS)

    write_csv('region.csv',
              ['id', 'name', 'code', 'parent_id', 'level'],
              REGIONS)

    write_csv('orders.csv',
              ['id', 'order_no', 'user_id', 'total_amount', 'pay_amount',
               'status', 'region_id', 'create_time', 'pay_time'],
              ORDERS)

    write_csv('sale_record.csv',
              ['id', 'order_id', 'product_id', 'quantity', 'unit_price',
               'subtotal', 'create_time'],
              SALE_RECORDS)

    print(f'\nGenerated data in {OUT_DIR}/')
    print(f'  Orders: {len(ORDERS)}, SaleRecords: {len(SALE_RECORDS)}')
    print(f'  Users: {len(USERS)}, Products: {len(PRODUCTS)}')


if __name__ == '__main__':
    main()
