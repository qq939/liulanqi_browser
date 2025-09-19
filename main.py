import sys
from PyQt6.QtCore import QUrl
from PyQt6.QtWidgets import QApplication, QMainWindow, QToolBar, QLineEdit, QPushButton
from PyQt6.QtWebEngineWidgets import QWebEngineView

class Browser(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("简易浏览器")
        self.setGeometry(100, 100, 1024, 768)
        
        # 创建浏览器引擎视图
        self.browser = QWebEngineView()
        self.browser.setUrl(QUrl("https://www.baidu.com"))
        self.setCentralWidget(self.browser)
        
        # 创建导航栏
        navbar = QToolBar()
        self.addToolBar(navbar)
        
        # 后退按钮
        back_btn = QPushButton("后退", self)
        back_btn.clicked.connect(self.browser.back)
        navbar.addWidget(back_btn)
        
        # 前进按钮
        forward_btn = QPushButton("前进", self)
        forward_btn.clicked.connect(self.browser.forward)
        navbar.addWidget(forward_btn)
        
        # 刷新按钮
        reload_btn = QPushButton("刷新", self)
        reload_btn.clicked.connect(self.browser.reload)
        navbar.addWidget(reload_btn)
        
        # 主页按钮
        home_btn = QPushButton("主页", self)
        home_btn.clicked.connect(self.navigate_home)
        navbar.addWidget(home_btn)
        
        # URL地址栏
        self.url_bar = QLineEdit()
        self.url_bar.returnPressed.connect(self.navigate_to_url)
        navbar.addWidget(self.url_bar)
        
        # 当URL改变时，更新地址栏
        self.browser.urlChanged.connect(self.update_url)
    
    def navigate_home(self):
        self.browser.setUrl(QUrl("https://www.baidu.com"))
    
    def navigate_to_url(self):
        url = self.url_bar.text()
        if not url.startswith("http"):
            url = "http://" + url
        self.browser.setUrl(QUrl(url))
    
    def update_url(self, q):
        self.url_bar.setText(q.toString())

def main():
    app = QApplication(sys.argv)
    window = Browser()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()