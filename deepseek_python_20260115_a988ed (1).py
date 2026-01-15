# windows_launcher.py in Kodi add-on
import os
import subprocess
import xbmc
import xbmcgui

def launch_windows_app(app_path):
    """Launch Windows application from Kodi"""
    try:
        if os.path.exists(app_path):
            subprocess.Popen([app_path], shell=True)
            return True
        else:
            # Try common locations
            common_paths = [
                os.path.join(os.environ['PROGRAMFILES'], app_path),
                os.path.join(os.environ['PROGRAMFILES(X86)'], app_path),
                os.path.join(os.environ['APPDATA'], app_path)
            ]
            
            for path in common_paths:
                if os.path.exists(path):
                    subprocess.Popen([path], shell=True)
                    return True
            
            return False
    except:
        return False

# Example usage in your add-on:
def create_windows_apps_menu():
    apps = [
        ('Calculator', 'calc.exe'),
        ('Notepad', 'notepad.exe'),
        ('Chrome', 'Google\\Chrome\\Application\\chrome.exe'),
        ('File Explorer', 'explorer.exe'),
        ('Command Prompt', 'cmd.exe'),
        ('Task Manager', 'taskmgr.exe')
    ]
    
    for name, exe in apps:
        list_item = xbmcgui.ListItem(label=name)
        list_item.setArt({'icon': 'DefaultProgram.png'})
        xbmcplugin.addDirectoryItem(handle, 
                                   'plugin://your.addon.id/?action=launch&app=' + exe,
                                   list_item,
                                   isFolder=False)