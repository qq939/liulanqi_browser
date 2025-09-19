# 京东自动化操作模块
import time
import os
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException, NoSuchElementException
from webdriver_manager.chrome import ChromeDriverManager

class JDAutomation:
    """京东自动化操作类，用于实现京东网站的自动化操作，包括登录、搜索、添加购物车和下单"""
    
    def __init__(self, headless=False):
        """初始化浏览器驱动
        
        Args:
            headless: 是否使用无头模式（不显示浏览器界面）
        """
        self.options = webdriver.ChromeOptions()
        if headless:
            self.options.add_argument('--headless')
        self.options.add_argument('--disable-gpu')
        self.options.add_argument('--no-sandbox')
        self.options.add_argument('--disable-dev-shm-usage')
        self.options.add_experimental_option("excludeSwitches", ["enable-automation"])
        self.options.add_experimental_option('useAutomationExtension', False)
        
        self.driver = webdriver.Chrome(ChromeDriverManager().install(), options=self.options)
        self.driver.maximize_window()
        self.wait = WebDriverWait(self.driver, 10)
        
    def login(self, username=None, password=None):
        """登录京东账号
        
        Args:
            username: 用户名/手机号
            password: 密码
            
        Returns:
            bool: 登录是否成功
        """
        try:
            # 打开京东首页
            self.driver.get("https://www.jd.com/")
            
            # 点击登录按钮
            login_link = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "link-login")))
            login_link.click()
            
            # 等待登录界面加载
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "login-tab-r")))
            
            # 切换到账号密码登录
            account_login = self.driver.find_element(By.CLASS_NAME, "login-tab-r")
            account_login.click()
            
            # 如果提供了用户名和密码，则自动填写
            if username and password:
                # 输入用户名
                username_input = self.driver.find_element(By.ID, "loginname")
                username_input.clear()
                username_input.send_keys(username)
                
                # 输入密码
                password_input = self.driver.find_element(By.ID, "nloginpwd")
                password_input.clear()
                password_input.send_keys(password)
                
                # 点击登录按钮
                login_button = self.driver.find_element(By.ID, "loginsubmit")
                login_button.click()
                
                # 等待登录成功
                try:
                    self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "nickname")))
                    print("自动登录成功")
                    return True
                except TimeoutException:
                    print("自动登录失败，请手动完成登录")
            
            # 如果没有提供用户名和密码，或自动登录失败，则等待用户手动登录
            print("请在浏览器中手动完成登录操作...")
            try:
                # 等待用户登录成功
                self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "nickname")))
                print("登录成功")
                return True
            except TimeoutException:
                print("登录超时，请重试")
                return False
                
        except Exception as e:
            print(f"登录过程中出现错误: {e}")
            return False
    
    def search_product(self, keyword):
        """搜索商品
        
        Args:
            keyword: 搜索关键词
            
        Returns:
            bool: 搜索是否成功
        """
        try:
            # 确保在京东首页
            if "jd.com" not in self.driver.current_url:
                self.driver.get("https://www.jd.com/")
            
            # 查找搜索框并输入关键词
            search_input = self.wait.until(EC.presence_of_element_located((By.ID, "key")))
            search_input.clear()
            search_input.send_keys(keyword)
            
            # 点击搜索按钮
            search_button = self.driver.find_element(By.CLASS_NAME, "button")
            search_button.click()
            
            # 等待搜索结果加载
            self.wait.until(EC.presence_of_element_located((By.ID, "J_goodsList")))
            print(f"成功搜索: {keyword}")
            return True
            
        except Exception as e:
            print(f"搜索过程中出现错误: {e}")
            return False
    
    def add_to_cart(self, index=0):
        """将搜索结果中的商品添加到购物车
        
        Args:
            index: 商品在搜索结果中的索引（从0开始）
            
        Returns:
            bool: 添加购物车是否成功
        """
        try:
            # 等待商品列表加载
            goods_list = self.wait.until(EC.presence_of_element_located((By.ID, "J_goodsList")))
            
            # 获取所有商品
            goods = goods_list.find_elements(By.CLASS_NAME, "gl-item")
            
            if index >= len(goods):
                print(f"索引超出范围，共有{len(goods)}个商品，索引应小于{len(goods)}")
                return False
            
            # 选择指定索引的商品
            target_good = goods[index]
            
            # 滚动到商品位置
            self.driver.execute_script("arguments[0].scrollIntoView();", target_good)
            time.sleep(1)
            
            # 点击商品进入详情页
            target_good.find_element(By.CLASS_NAME, "p-img").click()
            
            # 切换到新打开的标签页
            self.driver.switch_to.window(self.driver.window_handles[-1])
            
            # 等待商品详情页加载
            self.wait.until(EC.presence_of_element_located((By.ID, "InitCartUrl")))
            
            # 点击加入购物车按钮
            add_cart_btn = self.driver.find_element(By.ID, "InitCartUrl")
            add_cart_btn.click()
            
            # 等待添加购物车成功提示
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "success-top")))
            print("成功添加商品到购物车")
            return True
            
        except Exception as e:
            print(f"添加购物车过程中出现错误: {e}")
            return False
    
    def checkout(self):
        """结算购物车中的商品
        
        Returns:
            bool: 下单是否成功
        """
        try:
            # 点击去购物车结算
            go_cart_btn = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "btn-addtocart")))
            go_cart_btn.click()
            
            # 等待购物车页面加载
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "cart-list")))
            
            # 确保商品被选中
            try:
                checkboxes = self.driver.find_elements(By.CSS_SELECTOR, ".jdcheckbox:not(:checked)")
                for checkbox in checkboxes:
                    if checkbox.is_displayed() and checkbox.is_enabled():
                        checkbox.click()
            except:
                pass
            
            # 点击去结算按钮
            checkout_btn = self.wait.until(EC.element_to_be_clickable((By.CLASS_NAME, "submit-btn")))
            checkout_btn.click()
            
            # 等待结算页面加载
            self.wait.until(EC.presence_of_element_located((By.CLASS_NAME, "order-summary")))
            
            # 点击提交订单按钮（注意：这里只模拟到提交订单前，不实际提交）
            # submit_order_btn = self.wait.until(EC.element_to_be_clickable((By.ID, "order-submit")))
            # submit_order_btn.click()
            
            print("已到达订单提交页面，请手动确认订单信息并提交")
            return True
            
        except Exception as e:
            print(f"结算过程中出现错误: {e}")
            return False
    
    def buy_toothpaste(self):
        """一键购买牙膏（完成从搜索到下单的完整流程）
        
        Returns:
            bool: 操作是否成功
        """
        # 搜索牙膏
        if not self.search_product("牙膏"):
            return False
        
        # 添加到购物车
        if not self.add_to_cart():
            return False
        
        # 结算
        if not self.checkout():
            return False
        
        return True
    
    def close(self):
        """关闭浏览器"""
        if self.driver:
            self.driver.quit()

# 示例用法
def main():
    # 创建京东自动化实例
    jd = JDAutomation(headless=False)
    
    try:
        # 登录
        if jd.login():
            # 一键购买牙膏
            jd.buy_toothpaste()
            
            # 等待用户手动完成后续操作
            input("按Enter键退出程序...")
    finally:
        # 关闭浏览器
        jd.close()

if __name__ == "__main__":
    main()