class Widget:
    def show(self):
        print("Hiển thị lên màn hình")
    def hide(self):
        print("Ẩn khỏi màn hình")
    def set_position(self, x: int, y: int):
        print(f"Đặt tại tọa độ ({x}, {y})")

class Button:
    def __init__(self):
        self._widget = Widget()
    def show(self):
        self._widget.show()

    def hide(self):
        self._widget.hide()

    def set_position(self, x: int, y: int):
        self._widget.set_position(x, y)

    def click(self):
        print("Nút đã được bấm!")


class Widget:
    def show(self):
        print("Hiển thị lên màn hình")

    def hide(self):
        print("Ẩn khỏi màn hình")

    def set_position(self, x: int, y: int):
        print(f"Đặt tại tọa độ ({x}, {y})")

class Button(Widget):
    def click(self):
        print("Nút đã được bấm!")

btn = Button()
btn.set_position(10, 20)
btn.show()
btn.click()

ui_elements= [Button(), Widget()]
for item in ui_elements:
    item.show()
