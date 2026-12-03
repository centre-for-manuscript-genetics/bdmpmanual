---
id: 169
title: 'Elements and Tags'
date: '2014-04-24T08:03:50+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=169'
---

<h3 style="text-align: justify;">Elements</h3>
<p style="text-align: justify;">Elements are the building blocks of markup languages such as XML. This is an example of a text element:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;text&gt;This is the text&lt;/text&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">An element starts with an opening tag (here: <a title="&lt;text&gt;" href="/index.php/encoding-text/text/"><code>&lt;text&gt;</code></a>), followed by its content (here: <strong>This is the text</strong>), and ends with a closing tag (here: <a title="&lt;text&gt;" href="/index.php/encoding-text/text/"><code>&lt;/text&gt;</code></a>).</p>


<hr />

<h3 style="text-align: justify;">Tags</h3>
<p style="text-align: justify;">Tags mark the start and the beginning of an element. There are three types of tags: opening tags, closing tags, and milestone tags:</p>

<ol style="padding-left: 30px; text-align: justify;">
	<li>An <strong>opening tag</strong> starts with an opening angled bracket (<strong>&lt;</strong>), followed by the element's name (here: <strong>text</strong>), and ends with a closing angled bracket (<strong>&gt;</strong>).</li>
	<li>A <strong>closing tag</strong> starts with an opening angled bracket and a backslash (<b>&lt;/</b>), followed by the element's name (here: <strong>text</strong>), and ends with a closing angled bracket (<strong>&gt;</strong>).</li>
	<li>A <strong>milestone tag</strong> represents what is called an <strong>empty element</strong>: an element that does not have any content. These empty elements can be used to point to a specific point in the text, rather than to a selection of text. A good example of an empty element is the one that represents a pagebreak: <a title="&lt;pb/&gt;" href="/index.php/encoding-text/pb/"><code>&lt;pb/&gt;</code></a>. A milestone tag starts with an opening angled bracket (<strong>&lt;</strong>), followed by the element's name (here: <strong>pb</strong>), and ends with a backslash and a closing angled bracket (<strong>/&gt;</strong>).</li>
</ol>
<p style="text-align: justify;">[table]
No.,type,description,example
1,opening tag,opens an element,"&lt;text&gt;"
2,closing tag, closes an element,"&lt;/text&gt;"
3,milestone tag, represents an empty element,"&lt;pb/&gt;"
[/table]</p>


<hr />

<h3 style="text-align: justify;">Nesting</h3>
<p style="text-align: justify;">Tags beget tags. In the following example, <a title="&lt;text&gt;" href="/index.php/encoding-text/text/"><code>&lt;text&gt;</code></a> is what we call the <strong>parent tag</strong> of <a title="&lt;body&gt;" href="/index.php/encoding-text/147-2/"><code>&lt;body&gt;</code></a> and <a title="&lt;body&gt;" href="/index.php/encoding-text/147-2/"><code>&lt;body&gt;</code></a> is the <strong>child tag</strong> of <a title="&lt;text&gt;" href="/index.php/encoding-text/text/"><code>&lt;text&gt;</code></a>.</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;text&gt;
	&lt;body&gt;The body of the text&lt;/body&gt;
&lt;/text&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]</p>
<p style="text-align: justify;">For an XML document to work, it needs to be well-formed. That means that all <strong>child tags</strong> have to be properly nested inside their <strong>parent tags</strong> like <a title="Matryoshka" href="http://en.wikipedia.org/wiki/Matryoshka_doll">Russian Matryoshka dolls</a>.</p>
<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>


[xml highlight="3"]
&lt;text&gt; &lt;body&gt;&lt;/body&gt; &lt;/text&gt;

is CORRECT
[/xml]

<em>while:</em>

[xml highlight="3"]
&lt;text&gt; &lt;body&gt;&lt;/text&gt; &lt;/body&gt; 

is INCORRECT
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[ebs-panel-footer]
NB: If you nest your tags incorrectly, your XML-document will produce an error when you try to visualize it in a browser.</p>
<p style="text-align: justify;">[/ebs-panel-footer]
[/ebs-panel]</p>


<hr />

<a name="Validation"></a>
<h3 style="text-align: justify;">Validation</h3>
<p style="text-align: justify;">While your XML will <strong>work</strong> (i.e.: be able to be displayed in a browser without producing any errors) as long as it is <strong>well-formed</strong>, it also needs to be <b>valid </b>if you want other people to be able to use and process it. In our case, because we work with <a title="TEI" href="http://www.tei-c.org">TEI</a>-compliant XML, this means that our code will need to comply to the <a title="TEI Guidelines" href="http://www.tei-c.org/Vault/P5/2.3.0/doc/tei-p5-doc/en/html/">TEI Guidelines</a>.</p>
<p style="text-align: justify;">These guidelines do not only specify <strong>which</strong> tags we can use (e.g.: that <a title="&lt;p&gt;" href="/index.php/encoding-text/p/"><code>&lt;p&gt;</code></a> describes a paragraph, or that <a title="&lt;del&gt;" href="/index.php/encoding-text/del/"><code>&lt;del&gt;</code></a> describes a deletion); they also contain a strict set of rules to specify exactly <strong>how</strong> we can use those tags. For example, they specify that the <a title="&lt;body&gt;" href="/index.php/encoding-text/body/"><code>&lt;body&gt;</code></a> tag (which represents a body of text) must always be the direct child of a <a title="&lt;text&gt;" href="/index.php/encoding-text/text/"><code>&lt;text&gt;</code></a> tag. This means that</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml highlight="8"]
&lt;TEI&gt;
	&lt;text&gt;
		&lt;body&gt;
		&lt;/body&gt;
	&lt;/text&gt;
&lt;/TEI&gt;

is CORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">while:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml highlight="6"]
&lt;TEI&gt;
	&lt;body&gt;
	&lt;/body&gt;
&lt;/TEI&gt;

is INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">To help you to follow these rules without having to look them up in the TEI Guidelines for every tag, we have decided to start de description of every tag with a table that contains that tag's <b>validation information</b>. Those tables should speak for themselves: every tag <strong>must be</strong> the direct child of one of the tags in its <strong>Contained by</strong> section, and every tag <strong>can only be</strong> the parent tag of those tags specified in its <strong>May Contain</strong> section. (The table also contains a list of the attributes that tag can contain, but we'll get to that in the next section when we're discussing <a title="Attributes and Their Values" href="/index.php/?page_id=171">Attributes and their Values</a>.)</p>
<p style="text-align: justify;">The BDMP's full validation schema can also be downloaded from our <a title="4. Validation" href="/index.php/the-tags/4-validation/">Validation</a> page.</p>