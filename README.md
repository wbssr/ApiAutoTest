# ApiAutoTest - 接口自动化测试框架

## 项目介绍
基于 Python + Requests + Pytest 的接口自动化测试框架，使用 Mockoon 搭建 Mock 服务器，覆盖用户增删改查完整业务流程。

## 技术栈
- Python 3.12
- Requests + Pytest
- Mockoon（本地 Mock 服务）
- HTML 测试报告

## 项目结构
- `api/`：业务接口封装（UserApi）
- `common/`：基础请求封装（BaseRequest）
- `conftest.py`：pytest fixture 配置（Token、headers）
- `test_user_flow.py`：测试用例（正常流程 + 异常场景 + 参数化）

## 前置条件

本项目使用 **Mockoon** 作为本地 Mock 服务器，运行测试前请确保：

1. 下载并安装 [Mockoon](https://mockoon.com/)
2. 启动 Mockoon，确保服务运行在 `http://localhost:3000`
3. 确认 `config.ini` 中的 `base_url` 指向 `http://localhost:3000`

## 运行方式

```bash
# 安装依赖
pip install requests pytest pytest-html

# 运行测试
pytest test_user_flow.py --html=report.html
