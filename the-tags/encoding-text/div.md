---
id: 328
title: '&lt;div&gt;'
date: '2014-04-30T15:05:35+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=328'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]

<span style="color: #000000;">Rules,Values</span>

<span style="color: #000000;">Contained by:,&lt;</span><a title="<back>" href="/index.php/the-tags/encoding-text/back/">back</a><span style="color: #000000;">&gt;|&lt;</span><a title="<body>" href="/index.php/the-tags/encoding-text/body/">body</a><span style="color: #000000;">&gt;|&lt;</span><a title="
<div>" href="/index.php/the-tags/encoding-text/div/">div</a><span style="color: #000000;">&gt;|&lt;</span><a title="<front>" href="/index.php/the-tags/encoding-text/front/">front</a><span style="color: #000000;">&gt;</span>
<span style="color: #000000;">May contain:,&lt;</span><a title="<anchor>" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/<span style="color: #000000;">&gt;|&lt;</span><a title="<delSpan>" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a><span style="color: #000000;">/&gt;|&lt;</span><a title="
<div>" href="/index.php/the-tags/encoding-text/div/">div</a><span style="color: #000000;">&gt;|&lt;</span><a title="<floatingText>" href="/index.php/the-tags/encoding-text/floatingText/">floatingText</a><span style="color: #000000;">&gt;|&lt;</span><a title="<l>" href="/index.php/the-tags/encoding-text/l/">l</a><span style="color: #000000;">&gt;|&lt;</span><a title="<lb/>" href="/index.php/the-tags/encoding-text/lb/">lb</a>/<span style="color: #000000;">&gt;|&lt;</span><a title="<lg>" href="/index.php/the-tags/encoding-text/lg/">lg</a><span style="color: #000000;">&gt;|&lt;</span><a title="metamark" href="/index.php/the-tags/encoding-text/metamark/">metamark</a><span style="color: #000000;">&gt;|&lt;</span><a title="" href="/index.php/the-tags/encoding-text/p/">p</a><span style="color: #000000;">&gt;|&lt;</span><a title="<pb/>" href="/index.php/the-tags/encoding-text/pb/">pb</a>/<span style="color: #000000;">&gt;|&lt;</span><a title="<sp>" href="/index.php/the-tags/encoding-text/sp/">sp</a><span style="color: #000000;">&gt;</span>
<span style="color: #000000;">Attributes:,<span style="color: #000000;">@</span></span><span style="color: #000000;"><strong>n</strong></span><span style="color: #000000;">|@</span><strong>rend</strong><span style="color: #000000;">|@</span><strong>type</strong>
[/table]

<hr>

<h3>&nbsp;What is it?</h3>
<p style="text-align: justify;">The <code>&lt;div&gt;</code> tag divides the<a title="<front>" href="/index.php/encoding-text/front/"><code>&lt;front&gt;</code></a>, <a title="<text>" href="/index.php/encoding-text/text/"><code>&lt;text&gt;</code></a>, and <a title="<back>" href="/index.php/encoding-text/back/"><code>&lt;back&gt;</code></a> tags up in divisions of any kind (chapters, sections, pages, etc.).</p>
<p style="text-align: justify;">Typescripts contain one&nbsp;<code>&lt;div&gt;</code> tag as a child of the <a title="<front>" href="/index.php/encoding-text/body/"><code>&lt;body&gt;</code></a> tag, with a <code>@type</code> attribute value "typescript".</p>
<p style="text-align: justify;">Manuscript notebooks contain one <code>&lt;div&gt;</code> for every page. They always come in pairs: one for each verso and one for each recto page. Both <code>&lt;div&gt;</code>s have an attribute <code>@type</code> with the value "page", and a <code>@rend</code> attribute with the values "verso" or "recto". See example underneath.</p>


<hr>

<h3>Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@type" active="active"]

The <code>@type</code> attribute explains what kind of division the tag represents. Possible attribute values are:
<ul>
 	<li><code>type="typescript"</code></li>
 	<li><code>type="page"</code></li>
 	<li><code>type="poem"</code></li>
 	<li><code>type="act"</code></li>
 	<li><code>type="scene"</code></li>
</ul>
[/ebs-tab]
[ebs-tab title="@n"]
<p style="text-align: justify;">The <code>@n</code> attribute contains the number of the section, poem, act,&nbsp;such as <code>n="01"</code>.</p>
<p style="text-align: justify;">If the <code>&lt;div&gt;</code>'s type is <code>"page"</code>, the <code>@n</code> attribute must be the same as the facsimile's name. This is usually the facsimile's page number followed by an <strong>r</strong>&nbsp;(for recto) or a <strong>v</strong>&nbsp;(for verso).</p>
[/ebs-tab]
[ebs-tab title="@rend"]

<span style="text-align: justify;">If the </span><code style="text-align: justify;">&lt;div&gt;</code><span style="text-align: justify;">'s </span><code style="text-align: justify;">@type</code><span style="text-align: justify;"> is </span><code style="text-align: justify;">"page"</code><span style="text-align: justify;">, the </span><code style="text-align: justify;">@rend</code><span style="text-align: justify;"> attribute indicates whether the page is recto (</span><code style="text-align: justify;">rend="recto"</code><span style="text-align: justify;">) or verso (</span><code style="text-align: justify;">rend="verso"</code><span style="text-align: justify;">).&nbsp;</span>

[/ebs-tab]
[/ebs-tabs]

<hr>

[ebs-panel style="panel-info"]
[ebs-panel-header]For example:[/ebs-panel-header]
[ebs-panel-content]

[xml]
&amp;lt;div type=&quot;page&quot; rend=&quot;verso&quot; n=&quot;01v&quot;&amp;gt;...&amp;lt;/div&amp;gt;
&amp;lt;div type=&quot;page&quot; rend=&quot;recto&quot; n=&quot;02r&quot;&amp;gt;...&amp;lt;/div&amp;gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

&nbsp;