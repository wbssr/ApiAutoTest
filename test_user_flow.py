import pytest

@pytest.mark.smoke
@pytest.mark.normal
class TestUserFlowV2:
    """阶段4：多场景 + 用例标记"""

    def test_user_full_flow(self, users_api, headers):
        # 1.创建
        data = {"name": "阶段4用户", "email": "v2@test.com"}
        res = users_api.create_user(data, headers=headers)
        user_id = res.json()["data"]["id"]

        # 2.查询
        users_api.get_user_detail(user_id, headers=headers)

        # 3.修改
        update_data = {"name": "阶段4改名"}
        users_api.update_user(user_id, update_data, headers=headers)

        # 4.删除
        users_api.delete_user(user_id, headers=headers)

        print("🎉 阶段4 全流程正常场景 通过")

@pytest.mark.abnormal
class TestUserAbnormal:
    """异常场景"""

    def test_create_user_no_header(self, users_api):
        data = {"name": "异常用户"}
        res = users_api.create_user(data)
        assert res.status_code == 401
        print("✅ 无token 401 异常场景 通过")


class TestUserParametrize:
    """参数化测试示例"""

    @pytest.fixture(autouse=True)
    def setup(self, users_api, headers):
        self.users_api = users_api
        self.headers = headers

    @pytest.mark.parametrize("name, email", [
        ("正常用户", "normal@test.com"),
        ("张三", "zhangsan@test.com"),
        ("李四", "lisi@test.com"),
        ("a" * 20, "long@test.com"),  # 长用户名，但 Mockoon 仍然返回 201
    ])
    def test_create_user_scenarios(self, name, email):
        """测试创建用户的多种成功场景（Mockoon 不校验数据）"""
        data = {"name": name, "email": email}
        resp = self.users_api.create_user(data, headers=self.headers)
        assert resp.status_code == 201
        print(f"✅ 创建成功: name={name}, email={email}")