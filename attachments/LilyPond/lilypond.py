# -*- coding: utf-8 -*-
import os, urllib, os.path
import subprocess

import wx

from pwiki.StringOps import mbcsEnc

WIKIDPAD_PLUGIN = (("InsertionByKey", 1), ("Options", 1))

def describeInsertionKeys(ver, app):
    """
    API function for "InsertionByKey" plugins
    Returns a sequence of tuples describing the supported
    insertion keys. Each tuple has the form (insKey, exportTypes, handlerFactory)
    where insKey is the insertion key handled, exportTypes is a sequence of
    strings describing the supported export types and handlerFactory is
    a factory function (normally a class) taking the wxApp object as
    parameter and returning a handler object fulfilling the protocol
    for "insertion by key" (see EqnHandler as example).

    ver -- API version (can only be 1 currently)
    app -- wxApp object
    """
    return ((u"li", ("html_single", "html_previewWX", "html_preview",
            "html_multi"), EqnHandler),)


class EqnHandler:
    """
    Class fulfilling the "insertion by key" protocol.
    """
    def __init__(self, app):
        self.app = app
        self.extAppExe = ""
        
    def taskStart(self, exporter, exportType):
        """
        This is called before any call to createContent() during an
        export task.
        An export task can be a single HTML page for
        preview or a single page or a set of pages for export.
        exporter -- Exporter object calling the handler
        exportType -- string describing the export type
        
        Calls to createContent() will only happen after a 
        call to taskStart() and before the call to taskEnd()
        """
        self.extAppExe = self.app.getGlobalConfig().get("main",
        "plugin_lilypond_exePath", "")
        
        if self.extAppExe:
            self.extAppExe = os.path.join(self.app.getWikiAppDir(),
                    self.extAppExe)
        
        
    def taskEnd(self):
        """
        Called after export task ended and after the last call to
        createContent().
        """
        pass


    def createContent(self, exporter, exportType, insToken):
        """
        Handle an insertion and create the appropriate content.

        exporter -- Exporter object calling the handler
        exportType -- string describing the export type
        insToken -- insertion token to create content for

        An insertion token has the following member variables:
            key: insertion key (unistring)
            value: value of an insertion (unistring)
            appendices: sequence of strings with the appendices

        Meaning and type of return value is solely defined by the type
        of the calling exporter.
        
        For HtmlExporter a unistring is returned with the HTML code
        to insert instead of the insertion.        
        """
        bstr = urllib.quote(mbcsEnc(insToken.value, "replace")[0])
        formula=insToken.value

        if not bstr:
            # Nothing in, nothing out
            return u""
        
        if self.extAppExe == "":
            # No path to Lilypond executable -> show message
            return u"<pre>" + _(u"[Please set path to Lilypond executable]") + \
                    "</pre>"
        # Temporary file generator
        tfs = exporter.getTempFileSet()
        pythonUrl = (exportType != "html_previewWX")
        # /qualcosa/qualcosaltro
        dstFullPath = tfs.createTempFile("", ".png", relativeTo="")
        start_dir=os.getcwd() # Remember the starting dir
        tmpdir=os.path.dirname(dstFullPath)
        os.chdir(tmpdir)
        # file:/qualcosa/qualcosaltro
        url = tfs.getRelativeUrl(None, dstFullPath, pythonUrl=pythonUrl)
        # Input for LateX process        
        template=ur'''
\paper{
  indent=0\mm
  line-width=120\mm
  oddFooterMarkup=##f
  oddHeaderMarkup=##f
  bookTitleMarkup = ##f
  scoreTitleMarkup = ##f
}
\layout {
  
}
%s
''' % formula
    # Qui tocca aggiungere qualche altro pezzo, sennò bisogna specificare anche altra roba
        urlly = dstFullPath[:-4]+".ly" # Temporary url for tex file
        
        lyfile=open(urlly, "w")
        lyfile.write(template)
        lyfile.close()
        # Run Lilypond process
        cmd = ( self.extAppExe,
                     "-dbackend=eps",
                     "-dno-gs-load-fonts",
                     "-dinclude-eps-fonts",
                     "--png" ,
                    # "-o %s" %os.path.splitext(urlly)[0],
                     urlly )
        proc=subprocess.Popen(cmd, stdout=subprocess.PIPE,stderr=subprocess.PIPE)
        trash=proc.communicate() # Eating the stdout > /dev/null
        # TODO: wrapping errors from stdout
        
        # Return to the starting directory
        os.chdir(start_dir)
        if  proc.returncode!=0:
            return u"<pre>" + u"[Lilypond error, check the sintax]\n%s"%trash[1] +\
                    u"</pre>"

        # Cleaning unuseful files
        base=os.path.splitext(urlly)[0]
        unuseful=[base+".eps",
                  base+"-1.eps",
                  base+".ly",
                  base+"-systems.count",
                  base+"-systems.tex",
                  base+"-systems.texi",
                ]
        for unuse in unuseful:
            os.remove(unuse)
        
        # Return appropriate HTML code for the image
        if exportType == "html_previewWX":
            # Workaround for internal HTML renderer
            return (u'<img src="%s" border="0" align="bottom" alt="formula" />'
                    u'&nbsp;') % url
        else:
            return u'<img src="%s" border="0" align="bottom" alt="formula" />' \
                    % url


    def getExtraFeatures(self):
        """
        Returns a list of bytestrings describing additional features supported
        by the plugin. Currently not specified further.
        """
        return ()




def registerOptions(ver, app):
    """
    API function for "Options" plugins
    Register configuration options and their GUI presentation
    ver -- API version (can only be 1 currently)
    app -- wxApp object
    """
    # Register option
    app.getDefaultGlobalConfigDict()[("main", "plugin_lilypond_exePath")] = u""
    
    # Register panel in options dialog
    app.addOptionsDlgPanel(LilypondOptionsPanel, u"  Lilypond")


class LilypondOptionsPanel(wx.Panel):
    def __init__(self, parent, optionsDlg, app):
        """
        Called when "Options" dialog is opened to show the panel.
        Transfer here all options from the configuration file into the
        text fields, check boxes, ...
        """
        wx.Panel.__init__(self, parent)
        self.app = app
        
        pt = self.app.getGlobalConfig().get("main", "plugin_lilypond_exePath", "")
        
        self.tfPath = wx.TextCtrl(self, -1, pt)
        
        mainsizer = wx.BoxSizer(wx.VERTICAL)

        inputsizer = wx.BoxSizer(wx.HORIZONTAL)
        inputsizer.Add(wx.StaticText(self, -1, _(u"Path to Lilypond:")), 0,
                wx.ALL | wx.EXPAND, 5)
        inputsizer.Add(self.tfPath, 1, wx.ALL | wx.EXPAND, 5)
        
        mainsizer.Add(inputsizer, 0, wx.EXPAND)
        
        self.SetSizer(mainsizer)
        self.Fit()

    def setVisible(self, vis):
        """
        Called when panel is shown or hidden. The actual wxWindow.Show()
        function is called automatically.
        
        If a panel is visible and becomes invisible because another panel is
        selected, the plugin can veto by returning False.
        When becoming visible, the return value is ignored.
        """
        return True

    def checkOk(self):
        """
        Called when "OK" is pressed in dialog. The plugin should check here if
        all input values are valid. If not, it should return False, then the
        Options dialog automatically shows this panel.
        
        There should be a visual indication about what is wrong (e.g. red
        background in text field). Be sure to reset the visual indication
        if field is valid again.
        """
        return True

    def handleOk(self):
        """
        This is called if checkOk() returned True for all panels. Transfer here
        all values from text fields, checkboxes, ... into the configuration
        file.
        """
        pt = self.tfPath.GetValue()
        
        self.app.getGlobalConfig().set("main", "plugin_lilypond_exePath", pt)


