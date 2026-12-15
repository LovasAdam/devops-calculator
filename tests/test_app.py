import pytest
from app import app, calculate

@pytest.mark.parametrize('a,b,op,expected', [(2,3,'+',5),(7,2,'-',5),(3,4,'*',12),(8,2,'/',4)])
def test_calculate(a,b,op,expected):
    assert calculate(a,b,op) == expected

def test_zero():
    with pytest.raises(ValueError): calculate(1,0,'/')

def test_web():
    with app.test_client() as client:
        assert client.get('/').status_code == 200
        assert client.get('/health').json == {'status':'ok'}
        assert 'Eredmény: 42.0' in client.post('/', data={'a':'6','b':'7','op':'*'}).get_data(as_text=True)
