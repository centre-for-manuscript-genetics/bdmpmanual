---
id: 432
title: '&lt;speaker&gt;'
date: '2014-08-02T17:53:57+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=432'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;
<p style="text-align: left;">May Contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor/&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/encoding-text/delspan/">delSpan</a>/&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:,none
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;speaker&gt;</code> element is only used in the transcription of drama texts, to indicate who is speaking. The &lt;speaker&gt; element is always the direct child of the <a title="&lt;sp&gt;" href="/index.php/sp/"><code>&lt;sp&gt;</code></a> element. For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml highlight="3"]
&lt;sp&gt;&lt;speaker&gt;WILLIE:&lt;/speaker&gt; &lt;p&gt;&lt;seg&gt;Yes.&lt;/seg&gt;&lt;/p&gt;&lt;/sp&gt;

= CORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]

While:

[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml highlight="3"]
&lt;speaker&gt;WILLIE:&lt;/speaker&gt; &lt;sp&gt;&lt;seg&gt;Yes.&lt;/seg&gt;&lt;/sp&gt;

= INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]