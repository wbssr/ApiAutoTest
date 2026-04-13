from common.base_request import BaseRequest

class UserApi(BaseRequest):

    def login(self, headers=None):
        """模拟登录，获取token"""
        return self.post("/login", headers=headers)

    def get_users(self, headers=None):
        """获取用户列表"""
        return self.get("/users", headers=headers)

    def create_user(self, data, headers=None):
        """创建用户"""
        return self.post("/users", json=data, headers=headers)

    def get_user_detail(self, user_id, headers=None):
        """查询单个用户"""
        return self.get(f"/users/{user_id}", headers=headers)

    def update_user(self, user_id, data, headers=None):
        """修改用户"""
        return self.put(f"/users/{user_id}", json=data, headers=headers)

    def delete_user(self, user_id, headers=None):
        """删除用户"""
        return self.delete(f"/users/{user_id}", headers=headers)