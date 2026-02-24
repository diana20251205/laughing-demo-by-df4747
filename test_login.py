from playwright.sync_api import sync_playwright
import time

def test_login():
    """
    测试鑫智研平台登录功能
    使用用户名: yangning, 密码: 111111
    """
    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(headless=False)  # headless=False 显示浏览器界面，方便调试
        page = browser.new_page()
        
        try:
            # 导航到登录页面
            print("导航到登录页面...")
            page.goto("http://172.31.1.233/nocas/#/login", wait_until="networkidle")
            time.sleep(2)  # 等待页面完全加载
            
            # 填写用户名
            print("填写用户名...")
            username_input = page.locator("input.el-input__inner").first
            username_input.fill("yangning")
            time.sleep(1)
            
            # 填写密码
            print("填写密码...")
            password_input = page.locator("input[type='password']")
            password_input.fill("111111")
            time.sleep(1)
            
            # 点击登录按钮
            print("点击登录按钮...")
            login_button = page.locator("button.el-button.el-button--primary.el-button--small")
            login_button.click()
            time.sleep(3)  # 等待登录完成和页面跳转
            
            # 验证登录成功
            print("验证登录成功...")
            # 检查页面是否包含用户名称 "杨凝"
            page.wait_for_load_state("networkidle")
            time.sleep(2)
            
            # 获取页面文本内容，验证是否包含用户名称
            page_content = page.content()
            if "杨凝" in page_content:
                print("✅ 登录成功！用户已进入首页")
                # 截图保存登录成功后的页面
                page.screenshot(path="login_success.png")
                print("登录成功页面已保存为 login_success.png")
            else:
                print("❌ 登录失败！未找到用户名称")
                # 截图保存登录失败后的页面
                page.screenshot(path="login_failed.png")
                print("登录失败页面已保存为 login_failed.png")
                
        except Exception as e:
            print(f"❌ 测试过程中出现错误: {e}")
            # 截图保存错误页面
            page.screenshot(path="error.png")
            print("错误页面已保存为 error.png")
        finally:
            # 关闭浏览器
            print("关闭浏览器...")
            browser.close()

if __name__ == "__main__":
    print("开始测试鑫智研平台登录功能...")
    test_login()
    print("测试完成！")
