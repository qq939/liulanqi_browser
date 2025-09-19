# 京东模块命令行界面
import argparse
from .jd_playwright import JDPlaywright

def main():
    """京东自动化命令行入口"""
    parser = argparse.ArgumentParser(description="京东自动化工具 (Playwright版本)")
    parser.add_argument("--headless", action="store_true", help="使用无头模式（不显示浏览器界面）")
    parser.add_argument("--search", type=str, help="搜索商品关键词")
    parser.add_argument("--buy-toothpaste", action="store_true", help="一键购买牙膏")
    
    args = parser.parse_args()
    
    # 创建京东自动化实例
    jd = JDPlaywright(headless=args.headless)
    
    try:
        # 登录
        if jd.login():
            if args.buy_toothpaste:
                # 一键购买牙膏
                jd.buy_toothpaste()
            elif args.search:
                # 搜索商品
                jd.search_product(args.search)
                # 添加到购物车
                if input("是否将第一个商品添加到购物车？(y/n): ").lower() == 'y':
                    jd.add_to_cart()
                    # 结算
                    if input("是否进行结算？(y/n): ").lower() == 'y':
                        jd.checkout()
            else:
                print("请指定操作，使用 --help 查看帮助")
            
            # 等待用户手动完成后续操作
            input("按Enter键退出程序...")
        else:
            print("登录失败，程序退出")
    finally:
        # 关闭浏览器
        jd.close()

if __name__ == "__main__":
    main()