# 字节码是跨平台的中间表示，同一个 .pyc 可在任意装有 Python 的机器上运行
def greet(name: str) -> str:
    return f"Hello, {name}! 欢迎使用 Git。"


if __name__ == "__main__":
    print(greet("MiloLee821"))
    print("本地提交成功，推送到 GitHub 后即可在网页上看到这段代码。")