# 9. Tests (no API needed)
from datetime import timedelta
import pytest
from app import logic as L

@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch): monkeypatch.setattr(L, 'DB', tmp_path)

DAY = (L.now() + timedelta(days=2)).strftime('%Y-%m-%d')

def test_price(): assert L.menu()['zinger burger']['price'] == '1290'
def test_bill(): assert L.quote([('Zinger Burger', 2)], 'DHA Phase 6')['total'] == 3167
def test_missing_dish():
    with pytest.raises(ValueError): L.quote([('Pizza', 1)], 'DHA')
def test_bad_quantity():
    with pytest.raises(ValueError): L.quote([('Latte', 0)], 'DHA')
def test_bad_email():
    with pytest.raises(ValueError): L.place_order('A', 'bad', 'DHA', [('Latte', 1)])
def test_past_date():
    with pytest.raises(ValueError): L.free_table('2020-01-01', '19:00', 2)
def test_double_booking():
    L.book('A', 'a@x.com', DAY, '19:00', 10)
    with pytest.raises(ValueError): L.book('B', 'b@x.com', DAY, '20:00', 10)
def test_wrong_order_id():
    with pytest.raises(ValueError): L.complain('ORD-000000', 'a@x.com', 'cold')
