def test_api_health(api_client):
    response = api_client.request("GET", "/ping")
    assert response.status_code == 201
    assert response.text == "Created"
#import pytest
#from conftest import log_response

import pytest
from conftest import log_response


@pytest.mark.smoke
def test_api_health(api_client, report_log):
    """Проверка доступности API: GET /ping возвращает 201 и текст Created"""
    response = api_client.request("GET", "/ping")
    log_response(report_log, response)

    assert response.status_code == 201
    assert response.text == "Created"