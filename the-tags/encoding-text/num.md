---
id: 661
title: '&lt;num&gt;'
date: '2014-08-06T10:05:28+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=661'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"] Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;</p>
<p style="text-align: left;">Attributes:,none [/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">At the <a title="BDMP" href="http://www.beckettarchive.org">BDMP</a>, we only use  the <code>&lt;num&gt;</code> element to indicate pagenumbers. For numbers written (or stamped) on a document by an archivist, <a title="&lt;floatingText/&gt;" href="/index.php/the-tags/encoding-text/floatingText/">please refer to the &lt;floatingText&gt; element</a>.</p>


<hr />

[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]
<p style="text-align: justify;">The <code>&lt;num&gt;</code> element should always be the direct child of its own <code>&lt;metamark&gt;</code> element, which will need a <code>@function="pagenumber"</code> attribute.</p>
<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>


[xml]
&lt;pb n=&quot;06v&quot;/&gt;
&lt;metamark function=&quot;pagenumber&quot;&gt;&lt;num&gt;14&lt;/num&gt;&lt;/metamark&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[ebs-panel-footer]
NB: this example shows how the pagenumber we assign to a certain manuscript page (for documentary reasons) may differ from the page number that was written on the page by the author. For more information on the <code>&lt;metamark&gt;</code> tag that surrounds the <code>&lt;num&gt;</code> tag, <a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">see &lt;metamark&gt;</a>.</p>
<p style="text-align: justify;">[/ebs-panel-footer]
[/ebs-panel]</p>