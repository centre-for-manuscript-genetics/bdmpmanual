---
id: 588
title: '&lt;delSpan/&gt;'
date: '2014-08-05T13:59:16+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=588'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/index.php/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/index.php/the-tags/encoding-text/front/">front</a>&gt;&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;text&gt;" href="/index.php/the-tags/encoding-text/text/">text</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,none (empty element)
Attributes:,<span style="color: #2ea2cc;"><span style="color: #000000;">@<strong>extent</strong>|</span>@<strong>spanTo</strong><span style="color: #000000;">|</span>@<strong>type</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">A so-called <code>&lt;delSpan/&gt;</code> denotes a larger passage that was canceled in its entirety, or otherwise 'marked as used'. Because <code>&lt;delSpan/&gt;</code>s typically do not abide to the usual nesting rules, we cannot use normal start-and-end tags to mark these passages. Instead, we need to use two empty elements, and link them together to mark the extent of the deleted passage. The first of these two empty elements is the <code>&lt;delSpan/&gt;</code> element itself, which is further detailed below, and the second element is an <code>&lt;anchor/&gt;</code> element. Because these two go hand in hand to form a single <code>&lt;delSpan/&gt;</code>, <a title="&lt;anchor/&gt;" href="/index.php/the-tags/encoding-text/anchor/">please also read our page on the &lt;anchor/&gt; element</a>.</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@spanTo" active="active"]
<p style="text-align: justify;">The value of the <code>@spanTo</code> attribute always starts with a hashtag (<strong>#</strong> - read: <a title="Special Case: @xml:id" href="/index.php/general-remarks/special-case-xmlid/">'Special Case: xml:id'</a> to find out why), followed by the <code>@xml:id</code> of the corresponding <code>&lt;anchor/&gt;</code> element (see: <a title="&lt;anchor/&gt;" href="/index.php/the-tags/encoding-text/anchor/">&lt;anchor/&gt;</a>).</p>
<p style="text-align: justify;">[/ebs-tab]
[ebs-tab title="@type"]</p>
<p style="text-align: justify;">We distinguish 3 types of <code>&lt;delSpan/&gt;</code>s:</p>

<ol>
	<li>heavily crossed out passages (<code>type="heavy"</code>),</li>
	<li>passages crossed out by means of a diagonal line (<code>type="line"</code>),</li>
	<li> and passages crossed out by means of a St. Andrew's cross (<code>type="cross"</code>).</li>
</ol>
[/ebs-tab]
[ebs-tab title="@extent"]

The <code>@extent</code> attribute marks the length of the <code>&lt;delSpan/&gt;</code>. At the moment we have only one value for <code>@extent</code>, and that is "paragraph".

[/ebs-tab]
[/ebs-tabs]

<hr />

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

[xml]

&lt;p&gt;
	&lt;delSpan spanTo=&quot;#anchor5&quot; type=&quot;cross&quot; extent=&quot;paragraph&quot;/&gt;
		DELETED PASSAGE
		&lt;note&gt;This whole paragraph has been crossed out using a
		St. Andrew's cross in black ink.&lt;/note&gt;
	&lt;anchor xml:id=&quot;anchor5&quot;/&gt;
&lt;/p&gt;
[/xml]

[/ebs-panel-content]

[ebs-panel-footer]

NB: This is an example of how the <code>&lt;delSpan/&gt;</code> and <code>&lt;anchor/&gt;</code> work together. To find out how the <code>&lt;anchor/&gt;</code> part of the example works, see: <a title="&lt;anchor/&gt;" href="/index.php/anchor/">&lt;anchor/&gt;</a>.

[/ebs-panel-footer]
[/ebs-panel]