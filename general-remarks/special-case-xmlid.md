---
id: 173
title: 'Special Case: @xml:id'
date: '2014-04-24T08:10:16+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=173'
---

<p style="text-align: justify;"><span style="text-align: justify;">Some tags will use an </span><code style="text-align: justify;">@xml:id</code><span style="text-align: justify;"> to refer to a single, specific element. For example, if we 'declare' in the </span><a title="&lt;teiHeader&gt;" href="/index.php/teiheader/"><code style="text-align: justify;">&lt;teiHeader&gt;</code></a><span style="text-align: justify;"> that Samuel Beckett is the author of the transcribed work by typing:</span></p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;author xml:id=&quot;SB&quot;&gt;
	&lt;name&gt;Samuel Beckett&lt;/name&gt;
&lt;/author&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;"><span style="text-align: justify;">the computer will know that every time we mention the initials "<strong>SB</strong>" as an attribute's value</span><span style="text-align: justify;">, we are referring to Samuel Beckett. To connect these initials back to the <code>@xml:id</code>, they have to be preceded by a hashtag (<strong>#</strong>). For example:</span></p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;del hand=&quot;#SB&quot;&gt; = CORRECT
&lt;del hand=&quot;SB&quot;&gt; = INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<hr />

<h3>Formal requirements:</h3>
<p style="text-align: justify;"><span style="text-align: justify;">For this system to work, every </span><code style="text-align: justify;">@xml:id</code><span style="text-align: justify;"> has to be </span><strong style="text-align: justify;">unique</strong><span style="text-align: justify;"> (no two occurrences in the same XML-document), and has to start with a </span><strong style="text-align: justify;">letter</strong>. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;seg xml:id=&quot;qdfjkls&quot;&gt; = CORRECT
&lt;seg xml:id=&quot;1qfqdfjk&quot;&gt; = INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;"><span style="text-align: justify;">The length of the </span><code style="text-align: justify;">@xml:id</code><span style="text-align: justify;"> may vary. Also, please do not use any spaces, and only use standard (</span><strong style="text-align: justify;">ASCII</strong><span style="text-align: justify;">) letters (</span><strong style="text-align: justify;">a-z</strong><span style="text-align: justify;">; </span><strong style="text-align: justify;">A-Z</strong><span style="text-align: justify;">), numbers (</span><strong style="text-align: justify;">0-9</strong><span style="text-align: justify;">), underscores (</span><strong style="text-align: justify;">_</strong><span style="text-align: justify;">) or dashes (</span><strong style="text-align: justify;">-</strong><span style="text-align: justify;">). </span></p>
<p style="text-align: justify;">[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]</p>
<p style="text-align: justify;">While XML syntax demands <code style="text-align: justify;">@xml:id</code>s to be unique in the document, the BDMP's cross-document functionalities require <code style="text-align: justify;">@xml:id</code>s to be <strong>unique across the entire module</strong>. A good way to achieve this is to start each value with a short code for the current document, such as 'ts1', 'ms1', 'ts2', and so on, followed by a random string of characters.</p>
<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>