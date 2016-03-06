# -*- coding: utf-8 -*-

# Insert Symbols plugin for Wikidpad 
# by alessandro orsi
# v0.3.3, 31 Jan 2011, license GPL


import wx
import sys
import re
import os
import pickle
from WikidPadStarter import VERSION_STRING


# Wikidpad version
WIKIDPAD_VERSION = VERSION_STRING[9:12]


# Gobals

USER_EXTENSIONS_PATH = os.path.join(os.path.dirname(os.path.realpath(os.sys.argv[0])), "user_extensions")

SYMBOLS_FILE = os.path.join(USER_EXTENSIONS_PATH, 'InsertSymbols.dat')

CONFIG_FILE = os.path.join(USER_EXTENSIONS_PATH, 'InsertSymbols.cfg')



# ////////////////////   
#   Helper functions
# \\\\\\\\\\\\\\\\\\\\

def create_config_file():

    """ Creates the configuration file InsertSymbols.cfg with standard options """
    
    conf_file = """# Configuration file for InsertSymbols plugin
#
# NOTE: if this file is not present or deleted, a new one will be
# automatically created with default values
#


# Font size in points for the symbols displayed in the list and in the Edit Symbols dialogue (only round numbers)
font_size = 10

# Width and height in pixels of the window displaying the list of symbols
list_width = 160
list_height = 185

# Width and height in pixels of the dialogue displayed to modify the list of symbols
dlg_width = 400
dlg_height = 180"""
    
    try:
    
        file = open(CONFIG_FILE, 'w')
    
        file.write(conf_file)
        
        file.close()
    
    except IOError:
        
        # error handling code here
        pass   


            
def read_config_file():

    """ Reads options from the configuration file InsertSymbols.cfg """
        
        
    # Options read from the config file are saved in a dictionary: options{option_name : value}
    options = {}

    try:
    
        file = open(CONFIG_FILE, 'r')


        for line in file:
            
            if '#' in line:
            
                line, comment = line.split('#',1)
            
            if '=' in line:

                option, value = line.split('=',1)
                
                option = option.strip()
                
                value = value.strip()
                
                options[option] = value
                
        file.close()
        
        return options

        
    except IOError:
    
        # cfg file does not exist
        return None

        

def parse_options(options):
    
    """ Converts all the option values of the configuration file InsertSymbols.cfg to integer 
        and performs some basic checks on the values  """
    
    # Check if all options are present
    option_keywords = ['font_size', 'list_width', 'list_height', 'dlg_width', 'dlg_height']
    
    for keyword in option_keywords:
    
        if keyword not in options:
            
            # debug line
            # print 'parse_options(): ' + keyword + ' value not found. Check your configuration file.'
            
            msg = '\'' + keyword + '\'' + ' option missing\n\nCheck your configuration file.'
            
            wx.MessageBox(msg, caption='Insert Symbols', style=wx.OK | wx.ICON_EXCLAMATION)

            
            return None
            
    
    # Convert options values to integers 
    for option in options.keys():
    
        try:
        
            options[option] = int(options[option])
            
            # debug line
            # print 'parse_options(): ' + option + '=' + `options[option]`
            
        except:

            # debug line
            # print 'parse_options(): ' + option + '=' + options[option] +' is not a valid value. Check your configuration file.'
            
            msg = option + '=' + options[option] + ' is not a valid value\n\nCheck your configuration file.'
            
            wx.MessageBox(msg, caption='Insert Symbols', style=wx.OK | wx.ICON_EXCLAMATION)
            
            return None

    
    return options


        
def get_wikidpad_font(wiki, font_size):
            
    """ Retrieve the global font face used in the editor view for the current wiki
        If no global font face is set, revert to the default one (monospaced)  """

    # We have to check which Wikidpad version is running to use either 
    # getGlobalAttributeValue() for WP_2.1, or getGlobalPropertyValue() for WP_2.0,
    # or getGlobalProperties() for WP_1.9

    if WIKIDPAD_VERSION == '1.9':

            globalProps = wiki.getWikiData().getGlobalProperties()
            font_name = globalProps.get("global.font")
             
    elif WIKIDPAD_VERSION == '2.0':

            font_name = wiki.getWikiDocument().getGlobalPropertyValue(u"font")
            
    else:
            
            font_name = wiki.getWikiDocument().getGlobalAttributeValue(u"font")
           
    if font_name is None:
        font_name = wiki.presentationExt.faces["mono"]
        
    # Set font style: pointSize, family, style, weight, underline=False, face
    font = wx.Font(font_size, wx.DEFAULT, wx.NORMAL, wx.NORMAL, False, font_name)
        
    return(font)
    


def make_symbols_string():
                
    symbols = load_symbols_list()

    # debug line
    # print "make_symbols_string(): symbols list loaded from InsertSymbols.dat = " +  `symbols`

    # Build comma separated string of symbols

    symbols_string = ''

    for symbol in symbols:
        
        symbol_comma = symbol + ", "
        
        symbols_string = symbols_string + symbol_comma
    
    # strip trailing comma and space
    symbols_string = symbols_string.rstrip(', ')

    # debug line
    # print 'make_symbols_string(): generated symbols string from the list = ' + symbols_string
    
    return(symbols_string)

    

def update_symbols(symbols):
    
    """ update InsertSymbols.dat with the new symbols entered in the dialogue """

    # debug line
    # print 'update_symbols (): text_ctrl value passed here = ' + symbols

    # Sanitize string 
    symbols = re.sub('\s+', '', symbols)    # remove spaces
    symbols = symbols.rstrip(',')           # remove possible trailing comma
    
    # debug line
    # print 'update_symbols (): string after sanitizing text_ctrl value = ' + symbols

    
    # Assign symbols to a list
    symbol_list = symbols.split(',')

    # debug line
    # print 'update_symbols (): list generated from the sanitized text_ctrl value string: ' + `symbol_list`


    # Save symbol list to file: InsertSymbols.dat
    save_symbols_list(symbol_list)

        


# ////////////////////   
#     I/O functions
# \\\\\\\\\\\\\\\\\\\\

def save_symbols_list(symbols):

    """ Saves a pickled list of symbols to InsertSymbols.dat """
 
    file = open(SYMBOLS_FILE, 'wb')
    
    # Pickle symbols list
    pickle.dump(symbols, file, 1)
    
    file.close()
 
 
def load_symbols_list():
    
    """ Returns an unicode list of symbols """
    
    # Check if the file InsertSymbols.dat is present
    
    try:
    
        file = open(SYMBOLS_FILE, 'rb')
        
        # Unpickle symbols list
        symbols = pickle.load(file)
   
        file.close()
        
    except IOError:
        
        # InsertSymbols.dat does not exist: create one with a standard list of symbols
               
        symbols = [u'→', u'←', u'•', u'√', u'±', u'≠', u'×', u'÷', u'↑', u'↓', u'↔']
        
        # debug line
        # print 'load_symbols_list(): standard symbol list generated when InsertSymbols.dat does not exist = ' + `symbols`
         
        save_symbols_list(symbols)
    
    
    return(symbols)

 
 

# //////////////////////   
#   Wikidpad menu item
# \\\\\\\\\\\\\\\\\\\\\\

# descriptor for EditorFunctions plugin type
WIKIDPAD_PLUGIN = (("MenuFunctions",1),)


def describeMenuItems(wiki):

    return ((insert_symbols, u'Insert symbols\tCtrl-Alt-I' , ''),)

    

    
# //////////////////////////
#          WX CLASSES
# \\\\\\\\\\\\\\\\\\\\\\\\\\

    
# ////////////////////////
#   New symbols dialogue 
# \\\\\\\\\\\\\\\\\\\\\\\\

class NewSymbolsDialogue ( wx.Dialog ):

    """ Builds Edit Symbols dialogue """

    def __init__( self, parent, dlg_width, dlg_height ):
        wx.Dialog.__init__ ( self, parent, id = wx.ID_ANY, title = u'Edit symbols', pos = wx.DefaultPosition, size = wx.Size( dlg_width, dlg_height ), style = wx.CAPTION|wx.CLOSE_BOX|wx.SYSTEM_MENU )
        
        self.SetSizeHintsSz( wx.DefaultSize, wx.DefaultSize )
        
        v_sizer1 = wx.BoxSizer( wx.VERTICAL )
        
        # Label
        self.label = wx.StaticText( self, wx.ID_ANY, u"Comma separated list of symbols to insert in the list:", wx.DefaultPosition, wx.DefaultSize, wx.ALIGN_LEFT )
        self.label.Wrap( -1 )
        v_sizer1.Add( self.label, 0, wx.ALL, 5 )
        
        # Text Control
        self.text_ctrl = wx.TextCtrl( self, wx.ID_ANY, wx.EmptyString, wx.DefaultPosition, wx.DefaultSize, wx.TE_CHARWRAP | wx.TE_MULTILINE )
        v_sizer1.Add( self.text_ctrl, 1, wx.ALL | wx.EXPAND, 5 )

        # Line
        self.m_staticline1 = wx.StaticLine( self, wx.ID_ANY, wx.DefaultPosition, wx.DefaultSize, wx.LI_HORIZONTAL )
        v_sizer1.Add( self.m_staticline1, 0, wx.ALL | wx.EXPAND, 5 )
        
        # Buttons
        std_btn_sizer = wx.StdDialogButtonSizer()
        self.std_btn_sizerOK = wx.Button( self, wx.ID_OK )
        std_btn_sizer.AddButton( self.std_btn_sizerOK )
        self.std_btn_sizerCancel = wx.Button( self, wx.ID_CANCEL )
        std_btn_sizer.AddButton( self.std_btn_sizerCancel )
        std_btn_sizer.Realize();
        v_sizer1.Add( std_btn_sizer, 1, wx.ALL | wx.EXPAND, 5 )

        # Set layout
        self.SetSizer( v_sizer1 )
        
        self.Layout()
                   
        self.Centre( wx.BOTH )
        
        self.SetFocus()     
        
                
        
        # //// Events binding \\\\
        
        # Catch Escape key when focus is on text control and buttons
        self.text_ctrl.Bind( wx.EVT_KEY_DOWN, self.onKeyPress )
        self.std_btn_sizerOK.Bind( wx.EVT_KEY_DOWN, self.onKeyPress )
        self.std_btn_sizerCancel.Bind( wx.EVT_KEY_DOWN, self.onKeyPress )
        

        self.std_btn_sizerOK.Bind( wx.EVT_BUTTON, self.OnOk )
        
        self.std_btn_sizerCancel.Bind( wx.EVT_BUTTON, self.OnCancel )
        


    
    
    # //// Event handlers \\\\      
    
    def onKeyPress(self, event):
    
        """ Close dialogue window when Escape key is pressed """

        keycode = event.GetKeyCode()
        
        if keycode == wx.WXK_ESCAPE:
        
            self.EndModal(wx.ID_CANCEL)
            
        event.Skip()

    
    def OnOk( self, event ):

        symbols = self.text_ctrl.GetValue()
        
        update_symbols(symbols)
 
        self.EndModal(wx.ID_OK)
    
    
    def OnCancel( self, event ):
        
        self.EndModal(wx.ID_CANCEL)

        


# ////////////////////////   
#   Symbols list control
# \\\\\\\\\\\\\\\\\\\\\\\\

class SymbolsListCtrl( wx.ListCtrl ):

    """ Builds a ListCtrl widget and adds the symbols to the list """

    def __init__( self, parent, wiki, font ):
    
        wx.ListCtrl.__init__(self, parent, -1, (-1, -1), (-1, -1), wx.LC_REPORT|wx.LC_NO_HEADER|wx.LC_SINGLE_SEL)

        
        self.parent = parent    # wx.Frame
        
        self.wiki_ref = wiki
        
        self.InsertColumn(0, '', width=-1)

        # populate the list
        self.populate_list()            
        
        # set user-defined fontsize and Wikidpad's editor font
        self.SetFont(font)
        
        # Activate and set focus on the first element of the list
        self.SetItemState(0, wx.LIST_STATE_SELECTED, wx.LIST_STATE_SELECTED)
        self.SetItemState(0, wx.LIST_STATE_FOCUSED, wx.LIST_STATE_FOCUSED)

        
        
        # //// Event binding \\\\
         
        self.Bind(wx.EVT_LIST_ITEM_ACTIVATED, self.OnActivated)
        
        self.Bind(wx.EVT_KEY_DOWN, self.onKeyPress)
    
    
    # //// Methods \\\\
    
    def populate_list(self):
    
        """ Adds current symbols to the ListCtrl """
        
        symbols = load_symbols_list()
            
        # Add symbols to the list
        for symbol in symbols:

            self.InsertStringItem(sys.maxint, symbol)
            
        
    # //// Events handlers \\\\
    
    def onKeyPress(self, event):
    
        """ Close InsertSymbols window when Escape key is pressed """

        keycode = event.GetKeyCode()
        
        if keycode == wx.WXK_ESCAPE:
        
            self.parent.Destroy()
            
        event.Skip()


    def OnActivated(self, event):
    
        """ Inserts the selected symbol of the ListCtrl into Wikidpad editor """

        selected_item = self.GetNextItem(-1, wx.LIST_NEXT_ALL, wx.LIST_STATE_SELECTED)

        symbols = load_symbols_list()
        
        self.wiki_ref.getActiveEditor().ReplaceSelection(symbols[selected_item])
               
        self.parent.Destroy()  

    
    

# /////////////////
#   Symbols frame 
# \\\\\\\\\\\\\\\\\
    
class SymbolsWindow(wx.Frame):

    """ Builds wx.Frame for the ListCtrl and menu bar """

    def __init__(self,  parent, config_options):
        
        self.wiki_ref = parent
        
        self.cfg_options = config_options

        wx.Frame.__init__(self, parent, -1, 'Symbols', size=(self.cfg_options['list_width'], self.cfg_options['list_height']), style = wx.CAPTION | wx.SYSTEM_MENU | wx.CLIP_CHILDREN | wx.CLOSE_BOX | wx.RESIZE_BORDER | wx.FRAME_TOOL_WINDOW | wx.FRAME_FLOAT_ON_PARENT )
        
        
        # Get Wikidpad font style and use user defined fontsize:
        # we'll pass this to the ListCtrl and dialogue TextCtrl
        self.font = get_wikidpad_font(self.wiki_ref, self.cfg_options['font_size'])         
        
        
        # ///// Menu \\\\\
        
        ID_SET_SYMBOLS = wx.NewId()
       
        self.edit_menu = wx.Menu()
        
        self.edit_menu.Append(ID_SET_SYMBOLS, 'Modify symbols list', '')   
        
        self.menu_bar = wx.MenuBar()
        
        self.menu_bar.Append(self.edit_menu, '&Edit')
        
        self.SetMenuBar(self.menu_bar)

        
        # //// ListCtrl \\\\
        
        self.symbols_listctrl = SymbolsListCtrl(self, self.wiki_ref, self.font)

        
        
        # //// Events binding \\\\
        
        self.Bind(wx.EVT_MENU, self.OnSetSymbols, id=ID_SET_SYMBOLS)
        

    # ////  Event handlers \\\\
        
    def OnSetSymbols(self, event):
    
        """ Opens the New Symbols dialogue when the 'Set symbols list' menu item is selected.
            Updates the ListCtrl with the new symbols if Ok button is pressed """

        # Get current symbol list from InsertSymbols.dat
        text_ctrl_symbols = make_symbols_string();
 
 
        dlg = NewSymbolsDialogue( None, self.cfg_options['dlg_width'], self.cfg_options['dlg_height'] )

        # set user-defined fontsize and Wikidpad's editor font        
        dlg.text_ctrl.SetFont(self.font)
        
        # Fill the text_ctrl of the dialogue with the current list from InsertSymbols.dat
        dlg.text_ctrl.SetValue(text_ctrl_symbols)

        # show dialogue
        choice = dlg.ShowModal() 
        
        # If the Ok button was pressed in the dialogue, 
        # update the ListCtrl with the new content of InsertSymbols.dat
        if choice == wx.ID_OK:
        
            self.symbols_listctrl.DeleteAllItems()
            
            SymbolsListCtrl.populate_list(self.symbols_listctrl)
            
            
        self.Raise()    # for Linux, or the dialogue won't get the focus
        self.symbols_listctrl.SetFocus()
        
        dlg.Destroy()




#  ///////////////////////////////////////
#      Main function called by Wikidpad 
#  \\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\\

def insert_symbols(wiki, evt):


    # Read options from config file 
    options = read_config_file()

    # debug line
    # print '\n>>> Insert Symbols plugin call starts here <<<'

    # debug line
    # print '\ninsert_symbols(): options dictionary = ' + `options`
    
    
    if options is not None:
        
        # Parse options
        parsed_options = parse_options(options)
        
        
        # Check if there was some error in the config file options
        if parsed_options is None:

            # debug line
            # print '\n\nERROR in configuration file. Quitting...'
            
            return
            
    else:
    
        # debug line
        # print 'insert_symbols(): creating new configuration file with default options'
    
        create_config_file()
        
        options = read_config_file()
        
        parsed_options = parse_options(options)
    
    # debug line
    # print 'insert_symbols(): parsed options dictionary before passing it to SymbolsWindow() = ' + `parsed_options`
    
    
    # Create InserSymbols main window
    symbols_window = SymbolsWindow(wiki, parsed_options)

    symbols_window.Centre()

    symbols_window.Show()
    
    symbols_window.Raise()  # for Linux, or the dialogue won't get the focus
    symbols_window.symbols_listctrl.SetFocus()
    

#EOF