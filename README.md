# 简易浏览器

这是一个使用PyQt6和QtWebEngine构建的简易浏览器应用程序。

## 功能特点

- 基本的网页浏览功能
- 导航控制（前进、后退、刷新）
- 地址栏输入和URL导航
- 默认主页设置

## 安装要求

项目依赖以下Python包：

```
flask==2.3.3
requests==2.31.0
beautifulsoup4==4.12.2
selenium==4.15.2
pyqt6==6.6.1
webdriver-manager==4.0.1
```

此外，还需要安装PyQt6-WebEngine：

```
pip install PyQt6-WebEngine
```

## 使用方法

1. 确保已安装所有依赖包
2. 运行main.py文件启动浏览器

```bash
python main.py
```

## 快捷键

- 在地址栏输入URL后按Enter键导航到该网址
- 点击"主页"按钮返回默认主页（百度）

## 开发环境

- Python 3.x
- PyQt6
- QtWebEngine