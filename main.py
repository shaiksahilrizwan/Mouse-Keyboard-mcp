import pyautogui
x,y=pyautogui.position()
print(x,y)
print(pyautogui.onScreen(x,y))
print(pyautogui.size())
print(pyautogui.moveTo(500, 1000))
print(pyautogui.dragTo(x,y))