---
id: 884
title: '&lt;encodingDesc&gt;'
date: '2014-08-11T12:04:05+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=884'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;<a title="&lt;teiHeader&gt;" href="/index.php/the-tags/encoding-header/teiheader/">teiHeader</a>&gt;
May contain:,&lt;<a title="&lt;editorialDecl&gt;" href="/index.php/the-tags/encoding-header/encodingDesc/#editorialDecl">editorialDecl</a>&gt;|&lt;<a href="/index.php/the-tags/encoding-header/encodingDesc/#tagsDecl">tagsDecl</a>&gt;
Attributes:, none<span style="color: #2ea2cc;"><b> </b></span>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;encodingDesc&gt;</code> documents the relation between the electronic text and the original source document from which it was derived.</p>


<hr />

<h3 style="text-align: justify;">Sub-elements:</h3>
<a name="tagsDecl"></a>
<h5>&lt;tagsDecl&gt;</h5>
<p style="text-align: justify;">The <code>&lt;tagsDecl&gt;</code> element contains information about the tags that have been used to encode the document. We use it to specify the colors that were used to render the <code>@rend</code> attributes of the <code>&lt;add&gt;</code> and <code>&lt;del&gt;</code> tags in the <code>&lt;text&gt;</code> element. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;tagsDecl&gt;
	&lt;rendition xml:id=&quot;blueblackink&quot;&gt;#153E7E&lt;/rendition&gt;
	&lt;rendition xml:id=&quot;redink&quot;&gt;#B00000&lt;/rendition&gt;
	&lt;rendition xml:id=&quot;pencil&quot;&gt;#666666&lt;/rendition&gt;
&lt;/tagsDecl&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="editorialDecl"></a>
<h5>&lt;editorialDecl&gt;</h5>
<p style="text-align: justify;">The <code>&lt;editorialDecl&gt;</code> (editorial practice declaration) provides details of editorial principles and practices applied during the encoding of a text.</p>