```
# Reloads all plugins. For debugging for plugin developers.
# Install: Put the source into "WikidPad/user_extensions/reloadMenuPlugins.py" and restart WikidPad.
WIKIDPAD_PLUGIN = (("MenuFunctions",1),)

def describeMenuItems(wiki):
	return ((reloadMenuPluginsPlugin, "reloadMenuPlugins\t", "reloadMenuPluginsPlugin"),)

def reloadMenuPluginsPlugin(wiki, evt):
	wiki.reloadMenuPlugins()
```





**Source:** http://trac.wikidpad2.webfactional.com/wiki/ReloadMenuPlugins

