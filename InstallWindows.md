# Run Wikidpad From Source On Windows
[[BR]]


## What you will need

* **Python 2.6**,  download from [here](http://www.python.org/download/releases/)
* **wxPython 2.8**, download from [here](http://www.wxpython.org/)
* **SQLite3.dll**, download from [here](http://www.sqlite.org/index.html)

If you want to be able to use Internet Explorer as a renderer for Wikidpad preview, you will also need:

* **Comtypes**, download from [here](http://sourceforge.net/projects/comtypes/)

The version of each package above is not mandatory, they are the ones that the binary distribution of Wikidpad uses. You may want to experiment with others. The binary version of Wikidpad 1.9 is compiled against wxPython 2.6

Of course you will also need:

* **Wikidpad source code**, download from [here](http://wikidpad.sourceforge.net/)
[[BR]]

## Install

To make the examples easier, we'll suppose that:
[[BR]]

 - Python is installed in _C:\Python_

 - Wikidpad source code has been unpacked in _C:\Wikidpad_

Replace the paths above with the corresponding ones in your computer.
[[BR]]
[[BR]]

1. Install Python and wxPython 

1. Unpack Wikidpad source package in a folder of your choice

1. In _C:\Python\Lib\site-packages'' create a new file named ''Wikidpad_lib.pth''. Open the file with a text editor and add a line with the path to Wikidpad ''lib'' folder, in our example: ''C:\Wikidpad\lib_

1. Extract the SQLite package and copy sqlite3.dll in a folder included in your %PATH%, for example in your Python folder. To find out which folders are in the path, open a console window (Start -> Run -> cmd.exe) and type _set'', find the line that starts with ''Path''[[BR]][[BR]]**NOTE:** putting SQLite in your %PATH% can lead to problems if other programs need a different version of the library. A better solution is to put sqlite3.dll in the main Wikidpad folder, but to have Wikidpad find it there, you need to modify the file ''WikidPadStarter.py_ thus:[[BR]][[BR]]Find, around line 22:[[BR]][[BR]]`from Consts import CONFIG_FILENAME, CONFIG_GLOBALS_DIRNAME}}}[[BR]][[BR]]And just before this line add:[[BR]][[BR]]{{{os.environ["PATH"] = os.path.dirname(os.path.abspath(sys.argv[0])) + ";" + os.environ["PATH"]`

1. If you want to use Internet Explorer as a preview renderer, install _Comtypes_
[[BR]]

## Associate .wiki extension

To associate the .wiki extension with Wikidpad, so that your wikis open automatically in Wikidpad when you double-click on them:


1. Open an _Explorer_ window

 1. In the menu select: _Tools'' -> ''Folder Opions'', then click on the tab that reads ''File types_

1. Click on _New'' and create a new extension called ''wiki_

1. Select _wiki'' from the extensions list, click on ''Advanced'', then ''New_:

 In the _Action'' field choose a name for the action, for example ''open_

 In the _Application used to perform action'' field write, in quotes: the path to ''pythonw.exe'', followed by the path to ''Wikidpad.py_, followed by "%1". Quotes are necessary if any of the paths contains spaces.

 In our example it would be:

  "C:\Python\pythonw.exe" "C:\Wikidpad\WikidPad.py" "%1"


Now every time you double click on a file with .wiki extension it will open automatically with Wikidpad.

[[BR]]
**NOTE:** these instructions have been tested with a system running Windows XP SP2. In Vista and Windows7 there will probably be some difference. If you own one of those systems, please, feel free to update this page.







 


