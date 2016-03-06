"""
19-06-2009: created by bousch_AT_gmail.com
Do with it what you want, no warranty whatsoever.

This plugin lets you insert cvs files rendered as tables in your WikidPad preview or html export

Save this file as CsvTableIns.py (or any name you want) in your WikidPad/user_extensions folder.

put this tag in your page for comma separated files
[:csvtotable:'C:\path\to\file.csv']

put this tag in your page for semicolon separated files
[:csvtotable:'C:\path\to\file.csv';'delim=;']

for tab delimited files:
[:csvtotable:'C:\path\to\file.txt';'delim=	']

Hit preview and see your cvs rendered as a table.
"""

import os
from pwiki.StringOps import mbcsDec
import re

WIKIDPAD_PLUGIN = (("InsertionByKey", 1), )
QUOTED_DELIMITER_SAVE_REPLACE = "\xac" 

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
    return (
            (u"csvtotable", ("wikidpad_language",), CsvToTableHandler),
            )


class CsvToTableHandler:
    """
    Base class fulfilling the "insertion by key" protocol.
    """
    def __init__(self, app):
        self.app = app
        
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
        pass
        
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
        insToken -- insertion token to create content for (see also 
                PageAst.Insertion)

        An insertion token has the following member variables:
            key: insertion key (unistring)
            value: value of an insertion (unistring)
            appendices: sequence of strings with the appendices

        Meaning and type of return value is solely defined by the type
        of the calling exporter.
        
        For HtmlXmlExporter a unistring is returned with the HTML code
        to insert instead of the insertion.        
        """
        if not insToken.value:
            # Nothing in, nothing out
            return u""
        file = insToken.value
        delim = ','
        for a in insToken.appendices:
            if a.startswith("delim="):
                delim = str(a[len("delim="):])

        #reader = csv.reader(open(file, "rb"))
        lines = open(file, "rb").readlines();
        result = "++++ Output from:\n<<pre\n%s\n>>\n<<|\n" % file
        
        for row in lines:
            # save occurences of delim in quoted strings
            s = re.sub('".*?"', lambda m: re.sub(delim, QUOTED_DELIMITER_SAVE_REPLACE, m.group(0)), row)
            # replace remaining occurences of delim with |
            s = s.replace(delim, "|")
            # put back saved occurences of delim
            s = s.replace(QUOTED_DELIMITER_SAVE_REPLACE, delim)
            result += mbcsDec(s, "replace")[0]

        result += ">>\n"
        return result
        
        
    def getExtraFeatures(self):
        """
        Returns a list of bytestrings describing additional features supported
        by the plugin. Currently not specified further.
        """
        return ()

