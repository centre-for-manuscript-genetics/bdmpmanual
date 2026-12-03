---
id: 597
title: '&lt;anchor/&gt;'
date: '2014-08-05T14:17:44+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=597'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/EncodingManual/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/EncodingManual/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/EncodingManual/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date&gt;" href="/EncodingManual/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/EncodingManual/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/EncodingManual/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/EncodingManual/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/EncodingManual/the-tags/encoding-text/front/">front</a>&gt;&lt;<a title="&lt;head&gt;" href="/EncodingManual/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/EncodingManual/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/EncodingManual/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/EncodingManual/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/EncodingManual/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/EncodingManual/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/EncodingManual/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/EncodingManual/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/EncodingManual/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/EncodingManual/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/EncodingManual/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/EncodingManual/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/EncodingManual/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/EncodingManual/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/EncodingManual/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;text&gt;" href="/EncodingManual/the-tags/encoding-text/text/">text</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/EncodingManual/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,none (empty element)
Attributes:,<span style="color: #2ea2cc;">@<strong>xml:id</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">An <code>&lt;anchor/&gt;</code> element is a reference point in the XML document, that can be used to point to by other elements. We use the <code>&lt;anchor/&gt;</code> almost exclusively as the second part of a <code>&lt;delSpan/&gt;</code>, which denotes a larger passage that was canceled in its entirety, or otherwise 'marked as used'. Because <code>&lt;delSpan/&gt;</code>s typically do not abide to the usual nesting rules, we cannot use normal start-and-end tags to mark these passages. Instead, we need to use two empty elements, and link them together to mark the extent of the deleted passage. The first of these two empty elements is the <code>&lt;delSpan/&gt;</code> element (see: <a title="&lt;delSpan/&gt;" href="/EncodingManual/the-tags/encoding-text/delspan/">&lt;delSpan&gt;</a>), and the second element is an <code>&lt;anchor/&gt;</code> element, further detailed below.</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@xml:id" active="active"]</p>
<p style="text-align: justify;">For the possible values of the <code>@xml:id</code>, see: <a title="Special Case: @xml:id" href="/EncodingManual/general-remarks/special-case-xmlid/">'Special case: xml:id'</a>. Apart from the usual rules for <code>@xml:id</code>s, it is of course important that the anchor's <code>@xml:id</code> has the same value (minus a hashtag) as the <code>&lt;delSpan&gt;</code>'s <code>@spanTo</code> value (see: <a title="&lt;delSpan/&gt;" href="/EncodingManual/the-tags/encoding-text/delspan/">&lt;delSpan/&gt;</a>).</p>
<p style="text-align: justify;">[/ebs-tab]
[/ebs-tabs]</p>


<hr />

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

[xml]
&lt;pre&gt;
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
NB: This is an example of how the <code>&lt;delSpan/&gt;</code> and <code>&lt;anchor/&gt;</code> work together. To find out how the <code>&lt;delSpan/&gt;</code> part of the example works, see: <a title="&lt;delSpan/&gt;" href="/EncodingManual/the-tags/encoding-text/delspan/">&lt;delSpan/&gt;</a>.

[/ebs-panel-footer]
[/ebs-panel]