---
id: 923
title: '&lt;date&gt;'
date: '2014-08-11T14:15:06+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=923'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;hi&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:,none
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;date&gt;</code> element indicates a date that was written onto the document.</p>


<hr />
[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]
The <code>&lt;date&gt;</code> element must always be the direct child of a &lt;p&gt; tag.
[/ebs-panel-content]
[/ebs-panel]
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]


[xml highlight="3"]
&lt;p&gt;&lt;date&gt;2/2/2014&lt;/date&gt;&lt;p&gt;

is CORRECT
[/xml]

<em>while:</em>

[xml highlight="3"]
&lt;div&gt;&lt;date&gt;2/2/2014&lt;/date&gt;&lt;/div&gt;

is INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]