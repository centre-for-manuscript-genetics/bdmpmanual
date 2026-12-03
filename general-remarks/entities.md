---
id: 175
title: Entities
date: '2014-04-24T08:12:51+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=175'
---

<p style="text-align: justify;">For your XML transcription to be universally readable, it needs to be encoded in a unicode character set. More specifically, the encoding used is usually either <code>encoding="ISO-8859-1"</code> or <code>encoding="UTF-8"</code>. You can find this information in the very first tag of your XML-document:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;?xml version=&quot;1.0&quot; encoding=&quot;utf-8&quot;?&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">In practice, this means that all characters that are not standard keyboard characters (which include letters with or without accents, numbers, and interpunction) cannot be used as characters in the transcription. Instead, symbols and other non-standard characters need to be transcribed by means of their <strong>entity reference</strong>. This entity reference consists of an opening part ('<strong>&amp;</strong>') a reference number (preceded by a <strong>#</strong>) or phrase, and a closing part (always '<strong>;</strong>'). Here are some examples:</p>
<p style="text-align: justify;">[table]
,symbol,meaning,code
,©,copyright sign,"&amp;#169;"
,←,leftwards arrow,"&amp;#8592;"
,η,greek small letter eta,"&amp;#951;"
,œ,small oelig,"&amp;#339;"
,✓,check mark,"&amp;#10003;"
,⁁,caret insertion point (addition sign), "&amp;#8257;"
,‸,caret (smaller addition sign), "&amp;#8248;"
,<span style="font-family: arial;">₰</span>, deleatur (deletion sign), "&amp;#8368;"
[/table]</p>
<p style="text-align: justify;">Sometimes you might also need to encode symbols that are normally reserved for the XML encoding itself, such as the ampersand sign (<strong>&amp;</strong>) or angled brackets (<strong>&lt;</strong> or <strong>&gt;</strong>). To make sure the computer does not interpret these symbols incorrectly, you should also transcribe them as entities whenever they occur in the text:</p>
<p style="text-align: justify;">[table]
,symbol,meaning,code
,&amp;,ampersand,"&amp;amp;"
,&lt;,'lesser than' sign,"&amp;lt;"
,&gt;,'greater than' sign,"&amp;gt;"
[/table]</p>
<p style="text-align: justify;">If you come across other symbols that need to be transcribed, <a title="Entities" href="http://www.w3schools.com/html/html_entities.asp">you can find the entity codes for most characters here</a>. Or you can go to <a title="&amp;what search" href="http://www.amp-what.com/unicode/search/right%20arrow">amp-what.com</a> and try to describe the symbol in their search engine.</p>