# 京东模块主程序
from .jd_playwright import JDPlaywright

def run_jd_automation():
    """运行京东自动化程序"""
    print("启动京东自动化程序 (Playwright版本)...")
    print("该程序将自动在京东网站搜索并下单一款常用牙膏")
    
    # 创建京东自动化实例
    jd = JDPlaywright(headless=False)
    
    try:
        # 登录
        print("请在打开的浏览器中登录京东账号...")
        if jd.login():
            print("登录成功，开始执行自动购买牙膏流程")
            # 一键购买牙膏
            if jd.buy_toothpaste():
                print("已成功将牙膏添加到购物车并到达结算页面")
                print("请在浏览器中确认订单信息并手动完成支付")
            else:
                print("购买流程执行失败，请重试")
            
            # 等待用户手动完成后续操作
            input("操作完成后，按Enter键关闭浏览器并退出程序...")
        else:
            print("登录失败，程序退出")
    finally:
        # 关闭浏览器
        jd.close()
        print("浏览器已关闭，程序结束")

if __name__ == "__main__":
    run_jd_automation()