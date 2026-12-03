---
id: 860
title: '&lt;titleStmt&gt;'
date: '2014-08-11T11:07:29+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=860'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;<a title="&lt;fileDesc&gt;" href="/index.php/the-tags/encoding-header/filedesc/">fileDesc</a>&gt;
May contain:,&lt;<a title="&lt;author&gt;" href="/index.php/the-tags/encoding-header/titleStmt/#author">author</a>&gt;|&lt;<a title="&lt;funder&gt;" href="/index.php/the-tags/encoding-header/titleStmt/#funder">funder</a>&gt;|&lt;<a title="&lt;principal&gt;" href="/index.php/the-tags/encoding-header/titleStmt/#principal">principal</a>&gt;|&lt;<a title="&lt;respStmt&gt;" href="/index.php/the-tags/encoding-header/titleStmt/#respStmt">respStmt</a>&gt;|&lt;<a title="&lt;title&gt;" href="/index.php/the-tags/encoding-header/titleStmt/#title">title</a>&gt;
Attributes:, none<span style="color: #2ea2cc;"><b> </b></span>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;titleStmt&gt;</code> tag contains information about the title of the work the document belongs to, and those responsible for its content (both of the original document, and of its transcription, encoding, etc.).</p>


<hr />

<h3 style="text-align: justify;">Sub-elements:</h3>
<a name="title"></a>
<h5>&lt;title&gt;</h5>
<p style="text-align: justify;">The <code>&lt;title&gt;</code> element contains the title of the original document. We give it an <code>@xml:id</code> attribute with that title's abbreviation, to be able to reference back to it throughout the document. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;title xml:id=&quot;UNN&quot;&gt;The Unnamable&lt;/title&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="author"></a>
<h5>&lt;author&gt;</h5>
<p style="text-align: justify;">The <code>&lt;author&gt;</code> element contains the name of the document's author - in our case Samuel Beckett. We also give the <code>&lt;author&gt;</code> element an <code>@xml:id</code> for further reference, which contains the author's initials. The name itself is encoded within <code>&lt;name&gt;</code> tags (within the <code>&lt;author&gt;</code> element). For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;author xml:id=&quot;SB&quot;&gt;&lt;name&gt;Samuel Beckett&lt;/name&gt;&lt;/author&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="principal"></a>
<h5>&lt;principal&gt;</h5>
<p style="text-align: justify;">The <code>&lt;principal&gt;</code> tag contains the names of the principal editors who are responsible for the creation of the electronic text. Again, the <code>&lt;principal&gt;</code> tag is given an <code>@xml:id</code> for further reference, containing the editors' initials, and the names themselves are encoded within <code>&lt;name&gt;</code> tags (within the <code>&lt;principal&gt;</code> element). We open a new <code>&lt;principal&gt;</code> element for each editor in the list. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]

&lt;principal xml:id=&quot;DVH&quot;&gt;&lt;name&gt;Dirk Van Hulle&lt;/name&gt;&lt;/principal&gt;
&lt;principal xml:id=&quot;VN&quot;&gt;&lt;name&gt;Vincent Neyt&lt;/name&gt;&lt;/principal&gt;
&lt;principal xml:id=&quot;WD&quot;&gt;&lt;name&gt;Wout Dillen&lt;/name&gt;&lt;/principal&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="funder"></a>
<h5>&lt;funder&gt;</h5>
<p style="text-align: justify;">The <code>&lt;funder&gt;</code> tag contains the center (or individual, organization, etc.) that is responsible for the funding of the project. In our case, this is the <a title="CMG" href="https://www.uantwerpen.be/en/rg/centre-for-manuscript-genetics/">Centre for Manuscript Genetics </a>at the <a title="UAntwerp" href="https://www.uantwerpen.be/">University of Antwerp</a>. First comes the name of the organization (within <code>&lt;name&gt;</code> tags, and then comes the <code>&lt;address&gt;</code>, which is further subdivided into a series of address lines (<code>&lt;addrLine&gt;</code>). For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;funder&gt;
&lt;name&gt;Centre for Manuscript Genetics (UA)&lt;/name&gt;
	&lt;address&gt;
		&lt;addrLine&gt;Universiteit Antwerpen (UA)&lt;/addrLine&gt;
		&lt;addrLine&gt;Prinsstraat 13&lt;/addrLine&gt;
		&lt;addrLine&gt;B-2000 Antwerpen&lt;/addrLine&gt;
		&lt;addrLine&gt;Belgium&lt;/addrLine&gt;
		&lt;addrLine&gt;tel: +32 (0)3 220 42 46&lt;/addrLine&gt;
		&lt;addrLine&gt;email: dirk.vanhulle@ua.ac.be&lt;/addrLine&gt;
	&lt;/address&gt;
&lt;/funder&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="respStmt"></a>
<h5>&lt;respStmt&gt;</h5>
<p style="text-align: justify;">The <code>&lt;respStmt&gt;</code> tag contains more information on those who are responsible for different aspects of the encoded text. It starts with a <code>&lt;name&gt;</code>, followed by a short description of that person's specific responsibilities. Again, there is one <code>&lt;respStmt&gt;</code> for every person who needs to be mentioned. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;respStmt&gt;
	&lt;name&gt;Dirk Van Hulle&lt;/name&gt;
	&lt;resp&gt;SBDMP coordinator, encoding scheme, TEI customization&lt;/resp&gt;
&lt;/respStmt&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]