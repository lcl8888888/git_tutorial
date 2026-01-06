from PyQt6.QtWidgets import QApplication, QWidget,QLabel
import sys

app = QApplication(sys.argv)  # 创建一个应用
print(sys.argv)
print(app.arguments())

window = QWidget()
window.setWindowTitle("gxr")
window.resize(400, 300)  # w h
window.move(100, 100)  # topleft
window.show()

label=QLabel(window)
label.setText("hello world")
label.move(100,100)
label.resize(100,100)
label.setStyleSheet("background-color:red;padding:10px")
# label.setParent(window)
label.show()

sys.exit(app.exec())  # 开始执行程序，并且进入消息循环等待

#修改了
