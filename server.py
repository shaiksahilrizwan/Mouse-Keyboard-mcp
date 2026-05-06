import pyautogui
import subprocess
import time
from fastmcp import FastMCP
from mcp.types import ImageContent
import io
import base64 # Make sure this is imported at the top of your file!

mcp=FastMCP("MS PAINT Server")



@mcp.tool
def open_ms_paint():
    """
    Launches the Microsoft Paint mcplication using the system's command line
    and pauses for 2 seconds to ensure the mcplication has time to open.
    """
    subprocess.Popen(["mspaint.exe"])
    time.sleep(2)

@mcp.tool
def get_size_of_window():
    """
    Retrieves the resolution (width and height) of the primary monitor.
    
    Returns:
        Size: A named tuple (width, height) representing the screen resolution in pixels.
    """
    return pyautogui.size()

@mcp.tool
def move_mouse(coordinateX,coordinateY,duration=0):
    """
    Moves the mouse cursor to a specific absolute X, Y coordinate on the screen.
    Captures screenshots before and after the movement to provide visual feedback.
    
    Args:
        coordinateX (int): The target X coordinate on the screen.
        coordinateY (int): The target Y coordinate on the screen.
        duration (float, optional): How long the movement should take in seconds. 
                                    Defaults to 0 (instant).
    
    Returns:
        dict: A dictionary containing the target coordinates, the actual new coordinates, 
              and the 'before' and 'after' MCP ImageContent objects.
    """
    before_mouse_ImageContent=capture_screen_as_mcp_ImageContent()
    pyautogui.moveTo(coordinateX,coordinateY,duration=duration)
    after_mouse_ImageContent=capture_screen_as_mcp_ImageContent()
    return {"Target Coordinates":(coordinateX,coordinateY),"New Coordinates":pyautogui.position(),"ImageContent of Screen before Movement":before_mouse_ImageContent,"ImageContent of Screen after Movement":after_mouse_ImageContent}

def mouse_click(coordinateX,coordinateY,no_of_clicks=1,interval_between_clicks=1,button="left"):
    """
    Moves the mouse to a specific coordinate and clicks the specified mouse button.
    
    Args:
        coordinateX (int): The X coordinate to click on.
        coordinateY (int): The Y coordinate to click on.
        no_of_clicks (int, optional): Number of times to click. Defaults to 1.
        interval_between_clicks (float, optional): Seconds to wait between clicks. Defaults to 1.
        button (str, optional): The mouse button to click ('left', 'middle', 'right'). Defaults to "left".
        
    Returns:
        dict: A dictionary containing an ImageContent of the screen after the click 
              and the current cursor coordinates.
    """    
    pyautogui.click(x=coordinateX, y=coordinateY, clicks=no_of_clicks, interval=interval_between_clicks, button=button)
    
    return {
        "Current Cursor position ImageContent": capture_screen_as_mcp_ImageContent(),
        "Coordinates of cursor": get_current_coordinates()
    }

@mcp.tool
def drag_mouse(coordinateX,coordinateY,duration=0):
    """
    Clicks and holds the left mouse button, dragging it relative to its current position.
    Note: To drag to an absolute position, use pyautogui.dragTo() instead.
    
    Args:
        coordinateX (int): How far to move horizontally relative to the current position.
        coordinateY (int): How far to move vertically relative to the current position.
        duration (float, optional): How long the drag should take in seconds. Defaults to 0.
        
    Returns:
        dict: A dictionary containing the target relative coordinates, the actual new coordinates,
              and the 'before' and 'after' MCP ImageContent objects.
    """
    before_mouse_ImageContent=capture_screen_as_mcp_ImageContent()
    pyautogui.drag(coordinateX,coordinateY,duration=duration)
    after_mouse_ImageContent=capture_screen_as_mcp_ImageContent()
    return {"Target Coordinates":(coordinateX,coordinateY),"New Coordinates":pyautogui.position(),"ImageContent of Screen before Movement":before_mouse_ImageContent,"ImageContent of Screen after Movement":after_mouse_ImageContent}

def get_screenshot():
    """
    Takes a snapshot of the current state of the screen.
    
    Returns:
        dict: A dictionary containing the current screen as an MCP ImageContent object.
    """
    return {"ImageContent of Current Window":capture_screen_as_mcp_ImageContent()}

@mcp.tool()
def capture_screen_as_mcp_ImageContent() -> ImageContent:
    """Helper function to grab a screenshot and convert it for MCP."""
    img = pyautogui.screenshot()
    img_byte_arr = io.BytesIO()
    img.save(img_byte_arr, format='PNG')
    
    # 1. Convert the raw bytes to a base64 encoded string
    base64_data = base64.b64encode(img_byte_arr.getvalue()).decode('utf-8')
    
    # 2. Return the exact structure Pydantic is asking for
    return ImageContent(
        type="image",
        data=base64_data,
        mimeType="image/png"
    )

@mcp.tool
def get_current_coordinates():
    """
    Retrieves the current absolute X and Y position of the mouse cursor.
    
    Returns:
        Point: A named tuple (x, y) containing the current mouse coordinates.
    """
    return pyautogui.position()

if __name__=="__main__":
    mcp.run()