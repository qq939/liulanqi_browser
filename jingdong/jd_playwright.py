# 基于Playwright的京东自动化脚本
from playwright.sync_api import sync_playwright
import time
import logging

# 配置日志
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger('JDPlaywright')

class JDPlaywright:
    """使用Playwright实现京东自动化操作"""
    
    def __init__(self, headless=False):
        """初始化京东自动化类
        
        Args:
            headless (bool): 是否使用无头模式（不显示浏览器界面）
        """
        self.headless = headless
        self.playwright = None
        self.browser = None
        self.context = None
        self.page = None
        self._init_browser()
    
    def _init_browser(self):
        """初始化浏览器"""
        try:
            self.playwright = sync_playwright().start()
            self.browser = self.playwright.chromium.launch(headless=self.headless)
            self.context = self.browser.new_context(viewport={'width': 1280, 'height': 800})
            self.page = self.context.new_page()
            # 设置超时时间
            self.page.set_default_timeout(30000)  # 30秒
            logger.info("浏览器初始化成功")
        except Exception as e:
            logger.error(f"浏览器初始化失败: {e}")
            self.close()
            raise
    
    def login(self):
        """登录京东
        
        Returns:
            bool: 登录是否成功
        """
        try:
            # 访问京东首页
            self.page.goto("https://www.jd.com/")
            logger.info("已访问京东首页")
            
            # 检查是否已登录
            if self._is_logged_in():
                logger.info("已经登录京东")
                return True
            
            # 点击登录按钮
            self.page.click('a:has-text("你好，请登录")')
            logger.info("点击登录按钮")
            
            # 等待用户手动登录
            logger.info("请在浏览器中手动完成登录操作...")
            
            # 等待登录成功
            max_wait_time = 60  # 最长等待60秒
            start_time = time.time()
            while time.time() - start_time < max_wait_time:
                if self._is_logged_in():
                    logger.info("登录成功")
                    return True
                time.sleep(1)
            
            logger.warning("登录超时，请检查登录状态")
            return False
        except Exception as e:
            logger.error(f"登录过程出错: {e}")
            return False
    
    def _is_logged_in(self):
        """检查是否已登录
        
        Returns:
            bool: 是否已登录
        """
        try:
            # 检查页面上是否有用户名元素
            return self.page.query_selector('a:has-text("你好，请登录")') is None
        except:
            return False
    
    def search_product(self, keyword="牙膏"):
        """搜索商品
        
        Args:
            keyword (str): 搜索关键词，默认为"牙膏"
            
        Returns:
            bool: 搜索是否成功
        """
        try:
            # 确保在京东首页
            if "jd.com" not in self.page.url:
                self.page.goto("https://www.jd.com/")
            
            # 在搜索框中输入关键词
            self.page.fill('#key', keyword)
            logger.info(f"在搜索框中输入: {keyword}")
            
            # 点击搜索按钮
            self.page.click('.button')
            logger.info("点击搜索按钮")
            
            # 等待搜索结果加载
            self.page.wait_for_selector('.gl-item')
            logger.info("搜索结果加载完成")
            
            return True
        except Exception as e:
            logger.error(f"搜索商品出错: {e}")
            return False
    
    def add_to_cart(self, product_index=0):
        """将商品添加到购物车
        
        Args:
            product_index (int): 商品索引，0表示第一个商品
            
        Returns:
            bool: 添加购物车是否成功
        """
        try:
            # 获取商品列表
            products = self.page.query_selector_all('.gl-item')
            if not products or len(products) <= product_index:
                logger.error(f"找不到索引为{product_index}的商品")
                return False
            
            # 点击选中的商品
            products[product_index].click()
            logger.info(f"点击了第{product_index+1}个商品")
            
            # 切换到新打开的标签页
            self.page = self.context.pages[-1]
            
            # 等待商品详情页加载
            self.page.wait_for_selector('#choose-btns')
            logger.info("商品详情页加载完成")
            
            # 点击加入购物车按钮
            self.page.click('#InitCartUrl')
            logger.info("点击加入购物车按钮")
            
            # 等待添加成功提示
            self.page.wait_for_selector('.success-top')
            logger.info("成功添加到购物车")
            
            return True
        except Exception as e:
            logger.error(f"添加购物车出错: {e}")
            return False
    
    def checkout(self):
        """结算购物车商品
        
        Returns:
            bool: 结算是否成功
        """
        try:
            # 点击去购物车结算
            self.page.click('.success-btns .success-btn')
            logger.info("点击去购物车结算")
            
            # 等待购物车页面加载
            self.page.wait_for_selector('.cart-item-list')
            logger.info("购物车页面加载完成")
            
            # 确保商品被选中
            if not self.page.is_checked('.jdcheckbox'):
                self.page.check('.jdcheckbox')
                logger.info("选中商品")
            
            # 点击去结算按钮
            self.page.click('.common-submit-btn')
            logger.info("点击去结算按钮")
            
            # 等待结算页面加载
            self.page.wait_for_selector('.order-submit')
            logger.info("结算页面加载完成")
            
            # 点击提交订单按钮（注意：这里不实际点击，避免真实下单）
            # self.page.click('#order-submit')
            logger.info("到达提交订单页面，但不实际提交订单")
            
            return True
        except Exception as e:
            logger.error(f"结算过程出错: {e}")
            return False
    
    def buy_toothpaste(self):
        """一键购买牙膏
        
        Returns:
            bool: 购买流程是否成功
        """
        try:
            # 搜索牙膏
            if not self.search_product("牙膏"):
                return False
            
            # 添加到购物车
            if not self.add_to_cart():
                return False
            
            # 结算
            if not self.checkout():
                return False
            
            logger.info("牙膏购买流程执行完成")
            return True
        except Exception as e:
            logger.error(f"购买牙膏过程出错: {e}")
            return False
    
    def close(self):
        """关闭浏览器和Playwright"""
        try:
            if self.context:
                self.context.close()
            if self.browser:
                self.browser.close()
            if self.playwright:
                self.playwright.stop()
            logger.info("浏览器和Playwright已关闭")
        except Exception as e:
            logger.error(f"关闭浏览器出错: {e}")

# 示例用法
if __name__ == "__main__":
    jd = JDPlaywright(headless=False)
    try:
        if jd.login():
            jd.buy_toothpaste()
    finally:
        jd.close()