To install simply save it as "lilypond.py" and put it in your user_extensions directory under the Wikidpad directory in your installation (parallel to extensions etc..).

You need to install lilypond as a dependency (download it from the GNU lilypond site) and you have to set the lilypond executable path in Lilypond preferences:
* for linux users the path is under /usr/bin/lilypond
* for windows users the path is under C:\Program Files\[[LilyPond]]\usr\bin\lilypond
### Important
The plugin is tested with wikidpad version 2.0beta, and the  lilypond version 2.12.2 (current stable)
### Usage
The usage is simple if you know lilypond (if you don't know it it isn't so much useful)
for example:

```
[:li:'''
\relative c''{ c d e f}
''']
```
or with some staves:

```
[:li:'''
\new PianoStaff <<
\new Staff
\relative c''{c d e}
\new Staff 
\relative c{ \clef bass d e f}
>>
''']
```



-----

**Attachments**

* [lilypond.py](attachments/LilyPond/lilypond.py) (8419 bytes)




**Source:** http://trac.wikidpad2.webfactional.com/wiki/LilyPond

