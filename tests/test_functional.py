import pytest


@pytest.mark.parametrize(
    'method,url',
    [
        ('get_html', '/'),
        ('get_html', '/cldfdatasets'),
        ('get_html', '/languages'),
        ('get_html', '/zenodoconcepts'),
        ('get_html', '/contributions'),
        ('get_dt', '/zenodoconcepts'),
        ('get_dt', '/contributions'),
        ('get_dt', '/cldfdatasets'),
        ('get_dt', '/languages'),
        ('get_dt', '/units'),
    ]
)
def test_home(app, method, url):
    getattr(app, method)(url, status=200)
