import pytest
from api.user_api import UserApi

@pytest.fixture(scope="session")
def token():
    api = UserApi()
    resp = api.login()
    return resp.json()["data"]["token"]

# 新增：提供 UserApi 实例
@pytest.fixture
def users_api():
    """返回 UserApi 实例"""
    return UserApi()

# 新增：提供请求头（带 token）
@pytest.fixture
def headers(token):
    """返回带认证信息的请求头"""
    return {"Authorization": f"Bearer {token}"}