---
id: 79
title: '&lt;text&gt;'
date: '2014-04-23T14:43:22+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=79'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;TEI&gt;
May contain:,&lt;<a title="&lt;anchor/&gt;" href="/EncodingManual/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;body&gt;" href="/EncodingManual/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/EncodingManual/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;front&gt;" href="/EncodingManual/the-tags/encoding-text/front/">front</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/EncodingManual/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/EncodingManual/the-tags/encoding-text/lb/">lb</a>/&gt;
Attributes:,<span style="color: #2ea2cc;">@</span><strong><span style="color: #2ea2cc;">xml:id </span></strong>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;text&gt;</code> tag contains all of the text on de manuscript. It is placed at the same level as the <code>&lt;teiHeader&gt;</code>.</p>


<hr />

<h3 style="text-align: justify;">Attributes:</h3>
[ebs-tabs]
[ebs-tab title="@xml:id" active="active"]
<p style="padding-left: 30px; text-align: justify;">The content of the <code>@xml:id</code> in the <code>&lt;text&gt;</code> tag is the document's catalogue number: starting with MS for manuscripts, TX for published texts, and followed by the abbreviation of the holding library or archive (preferably 3 letters), followed by the catalogue number. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;text xml:id=&quot;MS-UoR-2934&quot;&gt;
	&lt;body&gt;
		&lt;div&gt;
			&lt;head&gt;…&lt;/head&gt;
			&lt;div&gt;…&lt;/div&gt;
		&lt;/div&gt;
	&lt;/body&gt;
&lt;/text&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
[/ebs-tab]
[/ebs-tabs]