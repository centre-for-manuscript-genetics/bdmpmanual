---
id: 361
title: '&lt;p&gt;'
date: '2014-05-05T14:42:57+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=361'
---

<h3 style="text-align: justify;">Validation Information:</h3>
<p style="text-align: justify;">[table border="1" colwidth="115"]</p>
<p style="text-align: justify;">Rules, Values</p>
<p style="text-align: justify;">Contained by:,&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;</p>
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingText/">floatingText</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;name&gt;" href="/index.php/the-tags/encoding-text/name/">name</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;</p>
<p style="text-align: justify;">Attributes:,none [/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">Strictly speaking, the <code>&lt;p&gt;</code> tag is only used to mark paragraphs in prose. When transcribing manuscripts (not typescripts!), however, formatting and hierarchical issues oblige us to use it to open and close every <a title="&lt;div&gt;" href="/index.php/encoding-text/div/"><code>&lt;div type="page"&gt;</code></a> as well. A typical manuscript page will therefore be transcribed as follows:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]
&lt;div type=&quot;page&quot; rend=&quot;recto&quot; n=&quot;01r&quot;&gt;
	&lt;pb n=&quot;01r&quot;/&gt;
	&lt;p&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
	&lt;/p&gt;
&lt;/div&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">If the first two sentences (<a title="&lt;seg&gt;" href="/index.php/seg/"><code>&lt;seg&gt;</code></a>) of that page are separated from the second two sentences by means of a paragraph break, the page is transcribed as follows:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;div type=&quot;page&quot; rend=&quot;recto&quot; n=&quot;01r&quot;&gt;
	&lt;pb n=&quot;01r&quot;/&gt;
	&lt;p&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
	&lt;/p&gt;
	&lt;p&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
	&lt;/p&gt;
&lt;/div&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]