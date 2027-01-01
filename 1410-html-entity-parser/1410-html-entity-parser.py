class Solution:
    def entityParser(self, text: str) -> str:
        r={'&quot;':'"','&apos;':"'",'&gt;':'>','&lt;':'<','&frasl;':'/','&amp;':'&'}
        for i in r:text=text.replace(i,r[i])
        return text