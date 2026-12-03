---
id: 892
title: '&lt;profileDesc&gt;'
date: '2014-08-11T12:20:49+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=892'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;<a title="&lt;teiHeader&gt;" href="/index.php/the-tags/encoding-header/teiheader/">teiHeader</a>&gt;
May contain:,&lt;<a title="&lt;encodingDesc&gt;" href="/index.php/the-tags/encoding-header/profileDesc/#handNotes">handNotes</a>&gt;|&lt;<a title="&lt;langUsage&gt;" href="/index.php/the-tags/encoding-header/profileDesc/#langUsage">langUsage</a>&gt;|&lt;<a title="&lt;listTranspose&gt;" href="/index.php/the-tags/encoding-header/profileDesc/#listTranspose">listTranspose</a>&gt;
Attributes:, none<span style="color: #2ea2cc;"><b> </b></span>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;profileDesc&gt;</code> provides information about the non-bibliographic aspects of the text.</p>


<hr />

<h3 style="text-align: justify;">Sub-elements:</h3>
<a name="handNotes"></a>
<h5>&lt;handNotes&gt;</h5>
<p style="text-align: justify;">The <code>&lt;handNotes&gt;</code> element contains a list of the different writing tools that were used. Each item in the list resides inside an individual <code>&lt;handNote&gt;</code> element. Those <code>&lt;handNote&gt;</code> elements are empty elements that contain the writing tool in their <code>@medium</code> attributes. The writing tool that was used the most throughout the document receives an extra <code>@scope</code> attribute, which has <code>"major"</code> as its value. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;handNotes&gt;
	&lt;handNote scope=&quot;major&quot; medium=&quot;blueblack_ink&quot;/&gt;
	&lt;handNote medium=&quot;red_ink&quot;/&gt;
	&lt;handNote medium=&quot;pencil&quot;/&gt;
&lt;/handNotes&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="langUsage"></a>
<h5>&lt;langUsage&gt;</h5>
<p style="text-align: justify;">The <code>&lt;langUsage&gt;</code> element contains a list of all the languages that were used in the document. Each item in the list resides within its own <code>&lt;language&gt;</code> element. Those <code>&lt;language&gt;</code> elements are empty elements that contain the language in question in an <code>@ident </code>attribute, which has the language's ISO code as its value. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;langUsage&gt;
	&lt;language ident=&quot;FR&quot;/&gt;
	&lt;language ident=&quot;EN&quot;/&gt;
&lt;/langUsage&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="listTranspose"></a>
<h5>&lt;listTranspose&gt;</h5>
<p style="text-align: justify;">The <code>&lt;listTranspose&gt;</code> element contains a list of all the transpositions that occur in the text. Each transposition in the list resides within its own <code>&lt;transpose&gt;</code> element, which in turn has two empty <code>&lt;ptr/&gt;</code> elements. These <code>&lt;ptr/&gt;</code> elements each have a <code>@target</code> attribute that contain the <code>@xml:id</code> of one of the two parts of the transposition (that occurs in the <code>&lt;text&gt;</code>), preceded by a hashtag (<strong>#</strong>). In this list, the <code>@xml:ids</code> occur in the sequence that they should occur in the reading text (after the transposition has taken place). For example:</p>
[ebs-panel style="panel-info"]

[ebs-panel-content]

[xml]
&lt;listTranspose&gt;
	&lt;transpose&gt;
		&lt;ptr target=&quot;#transpo2&quot;/&gt;
		&lt;ptr target=&quot;#transpo1&quot;/&gt;
	&lt;/transpose&gt;
&lt;/listTranspose&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

For more information, <a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">please refer to the &lt;seg&gt; tag (under the @type attribute, which can have a "transposition" value)</a>.