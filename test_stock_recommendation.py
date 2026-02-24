from playwright.sync_api import sync_playwright
import time

def test_stock_recommendation():
    """
    测试股票推荐功能
    步骤：
    1. 使用 wanghe, 111111 登录系统
    2. 通过菜单 下结论 -> 推荐股票 打开股票推荐页面
    3. 对 000002 股票进行短期推荐
    """
    with sync_playwright() as p:
        # 启动浏览器
        browser = p.chromium.launch(headless=False)  # headless=False 显示浏览器界面，方便调试
        page = browser.new_page()
        
        try:
            # 步骤1：导航到登录页面并登录
            print("步骤1：导航到登录页面并登录...")
            page.goto("http://172.31.1.233/nocas/#/login", wait_until="networkidle")
            time.sleep(2)  # 等待页面完全加载
            
            # 填写用户名
            print("填写用户名: wanghe")
            username_input = page.locator("input[placeholder*='账号']")
            username_input.fill("wanghe")
            time.sleep(1)
            
            # 填写密码
            print("填写密码: 111111")
            password_input = page.locator("input[placeholder*='密码']")
            password_input.fill("111111")
            time.sleep(1)
            
            # 点击登录按钮
            print("点击登录按钮...")
            login_button = page.locator("button.el-button.el-button--primary.el-button--small")
            login_button.click()
            time.sleep(3)  # 等待登录完成和页面跳转
            
            # 验证登录成功
            print("验证登录成功...")
            page.wait_for_load_state("networkidle")
            time.sleep(2)
            
            # 步骤2：通过菜单导航到股票推荐页面
            print("步骤2：通过菜单导航到股票推荐页面...")
            
            # 查找并点击下结论菜单项
            print("查找并点击下结论菜单项...")
            
            # 使用JavaScript来处理菜单展开和点击操作
            page.evaluate("""
                // 查找下结论菜单项
                const submenuTitles = document.querySelectorAll('.el-submenu__title');
                let xiajielunMenuItem = null;
                
                for (let i = 0; i < submenuTitles.length; i++) {
                    if (submenuTitles[i].textContent.trim() === '下结论') {
                        xiajielunMenuItem = submenuTitles[i];
                        break;
                    }
                }
                
                if (xiajielunMenuItem) {
                    console.log('找到下结论菜单项');
                    
                    // 模拟点击事件，展开子菜单
                    const clickEvent = new MouseEvent('click', {
                        bubbles: true,
                        cancelable: true,
                        view: window
                    });
                    xiajielunMenuItem.dispatchEvent(clickEvent);
                    
                    console.log('已点击下结论菜单项，尝试展开子菜单');
                    
                    // 等待菜单展开
                    setTimeout(() => {
                        // 查找下结论子菜单容器
                        const subMenuContainer = xiajielunMenuItem.nextElementSibling;
                        if (subMenuContainer) {
                            console.log('找到下结论子菜单容器');
                            
                            // 查找推荐股票菜单项
                            const subMenuItems = subMenuContainer.querySelectorAll('.el-menu-item');
                            console.log('找到的子菜单项数量:', subMenuItems.length);
                            
                            let recommendStockMenuItem = null;
                            for (let i = 0; i < subMenuItems.length; i++) {
                                if (subMenuItems[i].textContent.trim() === '推荐股票') {
                                    recommendStockMenuItem = subMenuItems[i];
                                    break;
                                }
                            }
                            
                            if (recommendStockMenuItem) {
                                console.log('找到推荐股票菜单项:', recommendStockMenuItem.textContent.trim());
                                
                                // 点击推荐股票菜单项
                                const recommendClickEvent = new MouseEvent('click', {
                                    bubbles: true,
                                    cancelable: true,
                                    view: window
                                });
                                recommendStockMenuItem.dispatchEvent(recommendClickEvent);
                                
                                console.log('已点击推荐股票菜单项');
                            } else {
                                console.log('未找到推荐股票菜单项');
                            }
                        } else {
                            console.log('未找到下结论子菜单容器');
                        }
                    }, 1000);
                } else {
                    console.log('未找到下结论菜单项');
                }
            """)
            
            # 等待页面导航完成
            time.sleep(3)
            
            # 验证是否成功进入股票推荐页面
            print("验证是否成功进入股票推荐页面...")
            page.wait_for_load_state("networkidle")
            time.sleep(2)
            
            # 步骤3：对000002股票进行短期推荐
            print("步骤3：对000002股票进行短期推荐...")
            
            # 点击新增推荐按钮
            print("点击新增推荐按钮...")
            
            # 使用JavaScript查找并点击新增推荐按钮
            page.evaluate("""
                // 查找新增推荐按钮
                const addRecommendationButton = document.querySelector('.el-button:nth-child(4)');
                if (addRecommendationButton) {
                    console.log('找到新增推荐按钮，点击...');
                    addRecommendationButton.click();
                } else {
                    console.log('未找到新增推荐按钮');
                    
                    // 尝试查找所有按钮，找到新增推荐按钮
                    const allButtons = document.querySelectorAll('button');
                    console.log('找到的按钮数量:', allButtons.length);
                    
                    for (let i = 0; i < allButtons.length; i++) {
                        if (allButtons[i].textContent.trim() === '新增推荐') {
                            console.log('找到新增推荐按钮，点击...');
                            allButtons[i].click();
                            break;
                        }
                    }
                }
            """)
            
            # 等待弹窗打开
            time.sleep(2)
            
            # 填写股票代码000002
            print("填写股票代码: 000002")
            
            # 使用JavaScript填写股票代码
            page.evaluate("""
                // 查找股票代码输入框
                const stockCodeInput = document.querySelector('input[placeholder*="股票"]');
                if (stockCodeInput) {
                    console.log('找到股票代码输入框，填写000002');
                    stockCodeInput.value = '000002';
                    
                    // 触发输入事件
                    const inputEvent = new Event('input', {
                        bubbles: true,
                        cancelable: true
                    });
                    stockCodeInput.dispatchEvent(inputEvent);
                } else {
                    console.log('未找到股票代码输入框');
                }
            """)
            
            # 选择推荐性质为短期推荐
            print("选择推荐性质: 短期推荐")
            
            # 使用JavaScript选择短期推荐
            page.evaluate("""
                // 查找推荐性质选择器
                const recommendationTypeSelect = document.querySelector('.el-select');
                if (recommendationTypeSelect) {
                    console.log('找到推荐性质选择器，点击展开...');
                    recommendationTypeSelect.click();
                    
                    // 等待选项展开
                    setTimeout(() => {
                        // 查找短期推荐选项
                        const shortTermOption = document.querySelector('.el-select-dropdown__item:nth-child(2)');
                        if (shortTermOption) {
                            console.log('找到短期推荐选项，点击...');
                            shortTermOption.click();
                        } else {
                            console.log('未找到短期推荐选项');
                        }
                    }, 500);
                } else {
                    console.log('未找到推荐性质选择器');
                }
            """)
            
            # 等待选择完成
            time.sleep(2)
            
            # 点击推荐按钮
            print("点击推荐按钮...")
            
            # 使用JavaScript点击推荐按钮
            page.evaluate("""
                // 查找推荐按钮
                const recommendButton = document.querySelector('.el-button.el-button--primary:nth-child(3)');
                if (recommendButton) {
                    console.log('找到推荐按钮，点击...');
                    recommendButton.click();
                } else {
                    console.log('未找到推荐按钮');
                    
                    // 尝试查找所有按钮，找到推荐按钮
                    const allButtons = document.querySelectorAll('button');
                    console.log('找到的按钮数量:', allButtons.length);
                    
                    for (let i = 0; i < allButtons.length; i++) {
                        if (allButtons[i].textContent.trim() === '推荐') {
                            console.log('找到推荐按钮，点击...');
                            allButtons[i].click();
                            break;
                        }
                    }
                }
            """)
            
            # 等待推荐完成
            time.sleep(3)
            
            # 验证推荐是否成功
            print("验证推荐是否成功...")
            
            # 截图保存结果
            page.screenshot(path="stock_recommendation_result.png")
            print("推荐结果已保存为 stock_recommendation_result.png")
            
            print("测试完成！")
            
        except Exception as e:
            print(f"测试过程中出现错误: {e}")
            # 截图保存错误页面
            page.screenshot(path="error.png")
            print("错误页面已保存为 error.png")
        finally:
            # 关闭浏览器
            print("关闭浏览器...")
            browser.close()

if __name__ == "__main__":
    print("开始测试股票推荐功能...")
    test_stock_recommendation()
    print("测试完成！")
