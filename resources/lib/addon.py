import sys
from urllib.parse import parse_qs
import xbmcplugin, xbmcgui

def list_root(handle):
    li = xbmcgui.ListItem(label="Search (not implemented)")
    xbmcplugin.addDirectoryItem(handle, "plugin://plugin.video.otakuclient?action=search", li, isFolder=True)
    xbmcplugin.endOfDirectory(handle)

def router(paramstring):
    params = parse_qs(paramstring[1:])
    action = params.get("action", ["root"])[0]
    handle = int(sys.argv[1])
    if action == "root":
        list_root(handle)

if __name__ == "__main__":
    router(sys.argv[2])
