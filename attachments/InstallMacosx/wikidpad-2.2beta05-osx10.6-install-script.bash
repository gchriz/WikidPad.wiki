#!/bin/bash -e
#
# Script to automate the installation of wikidpad and dependencies on Mac OSX
# as well as an Automator script to easily open wikidpad
#
# Confirmed on OSX 10.6.7 Intel machine
#
# Warning: This script worked for me, but may break yours! Use at own risk. No warranty whatsoever.


cd /tmp


#
# Step 1: Download and install a suitable version of python
#

echo "Downloading Python:"
curl -O 'http://www.python.org/ftp/python/2.7.2/python-2.7.2-macosx10.6.dmg'

echo "Mounting the disk image:"
hdiutil attach python-2.7.2-macosx10.6.dmg

echo "Starting the installer:"
open -W -a Installer.app "/Volumes/Python 2.7.2/Python.mpkg"

echo "Unmounting the disk image:"
hdiutil detach "/Volumes/Python 2.7.2"

#
# Step 2: Download and install a suitable version of wxPython
#

echo "Downloading wxPython:"
curl -O 'http://superb-sea2.dl.sourceforge.net/project/wxpython/wxPython/2.8.12.0/wxPython2.8-osx-unicode-2.8.12.0-universal-py2.7.dmg'

echo "Mounting the disk image:"
hdiutil attach wxPython2.8-osx-unicode-2.8.12.0-universal-py2.7.dmg

echo "Starting the installer:"
open -W -a Installer.app "/Volumes/wxPython2.8-osx-unicode-2.8.12.0-universal-py2.7/wxPython2.8-osx-unicode-universal-py2.7.pkg"

echo "Unmounting the disk image:"
hdiutil detach "/Volumes/wxPython2.8-osx-unicode-2.8.12.0-universal-py2.7"


# 
# Step 3: Download and install wikidpad (for the current user only) 
#

echo "Downloading wikidpad:"
curl -C - -O 'http://superb-sea2.dl.sourceforge.net/project/wikidpad/wikidpad/2.2/2.2beta05/WikidPad-2.2beta05-src.zip'
echo "Downloading wikidpad Automator app from wikidpad Trac website"
curl -O 'http://wikidpad2.webfactional.com/raw-attachment/wiki/InstallMacosx/wikidpad-2.2beta05.app.zip'

echo "Creating install folder (if it doesn't already exist) for wikidpad"
mkdir -p ~/bin-install/wikidpad-2.2beta05-src

echo "Extracting wikidpad to install folder"
cd ~/bin-install/wikidpad-2.2beta05-src
unzip /tmp/WikidPad-2.2beta05-src.zip

echo "Creating local user ~/Applications folder to house the Automator script (if it doesn't already exist)"
mkdir -p ~/Applications
cd ~/Applications
ditto -xk /tmp/wikidpad-2.2beta05.app.zip ./

echo "Opening Finder at ~/Applications folder to show you your new wikidpad launcher"
open -a Finder.app ~/Applications

echo "DONE!"
