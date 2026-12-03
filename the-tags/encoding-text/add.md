---
id: 511
title: '&lt;add&gt;'
date: '2014-08-05T08:33:27+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=511'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]

Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;

May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/delspan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #2ea2cc;">@<strong>hand</strong></span>|<span style="color: #2ea2cc;">@<strong>place</strong></span>|<span style="color: #2ea2cc;">@<strong>rend</strong></span>|<span style="color: #2ea2cc;">@<strong>resp</strong></span>|@<strong>type</strong>
[/table]

<hr />

<h3>What is it?</h3>
<p style="text-align: justify;">The <code>&lt;add&gt;</code> tag marks additions that have been inserted in the by the author (scribe, proofreader, editor, etc.)</p>


<hr />

<h3>Attributes</h3>
[ebs-tabs class="yourcustomclass"]
<p style="text-align: justify;">[ebs-tab title="@hand" active="active"]</p>
<p style="text-align: justify;">The <code>@hand</code> attribute indicates the author of the addition. At the moment we distinguish between three different hands:</p>

<ol>
	<li>handwritten additions made by Samuel Beckett (<code>hand="#SB"</code>),</li>
	<li>typewritten additions made by <em>anyone</em> - including Samuel Beckett (<code>hand="#typist"</code>),</li>
	<li>handwritten additions <em>not</em> made by Samuel Beckett (<code>hand="#unknown"</code>).</li>
</ol>
<p style="text-align: justify;">Please remember to start each <code>@hand</code> value with a hashtag (see: <a title="Special Case: @xml:id" href="/index.php/general-remarks/special-case-xmlid/">'Special Case: xml:id'</a>). For those rare cases where a handwritten addition was not made by Samuel Beckett and you <em>do know</em> <em>who wrote it</em>, start the value with a hashtag, followed by that person's initials. Make sure you also leave a <code>&lt;!--VINCENT: --&gt;</code> comment (see: <a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">&lt;note&gt;</a>) that mentions that person's full name, so we can easily find it and declare it in the <code>&lt;teiHeader&gt;</code>.</p>
<p style="text-align: justify;">[/ebs-tab]
[ebs-tab title="@place"]</p>
We distinguish 9 different types of additions:
<ol>
	<li>additions in the left margin of the text (<code>place="marginleft"</code>),</li>
	<li>additions in the right margin of the text (<code>place="marginright"</code>),</li>
	<li>additions in the bottom margin of the text (<code>place="marginbottom"</code>),</li>
	<li>additions in the top margin of the text (<code>place="margintop"</code>)</li>
	<li>supralinear additions (<code>place="supralinear"</code>)</li>
	<li>infralinear additions (<code>place="infralinear"</code>)</li>
	<li>facingleaf additions (<code>place="facingleaf"</code>)</li>
	<li>inline additions (<code>place="inline"</code>)</li>
	<li>overwritten additions (<code>place="overwritten"</code>)</li>
</ol>
[/ebs-tab]
[ebs-tab title="@rend"]
<p style="text-align: justify;">The <code>@rend</code> attribute indicates the writing tool used to make the addition. At the moment we distinguish between 5 different writing tool renditions:</p>

<ol>
	<li>additions made in <strong>blue ink</strong> (<code>rend="blue ink"</code>),</li>
	<li>additions made in <strong>black ink</strong> (<code>rend="black ink"</code>),</li>
	<li>additions made in ink <strong>darker than blue</strong>, but <strong>lighter than black</strong>: (<code>rend="blueblack ink"</code>),</li>
	<li>additions made in <strong>red ink</strong> (<code>rend="red ink"</code>)</li>
	<li>supralinear made using a <strong>pencil</strong> (<code>rend="pencil"</code>)</li>
</ol>
The 'ink' in these cases can both be a pen's ink, or a typewriter's ink ribbon.

[/ebs-tab]
[ebs-tab title="@resp"]
<p style="text-align: justify;">The <code>@resp</code> attribute indicates the person responsible for the addition's transcription, and its value consists of a hashtag (<strong>#</strong>), followed by the transcriber's initials. Please use your own initials when transcribing a text, or correcting someone else's tags.</p>
<p style="text-align: justify;">[/ebs-tab]</p>
<p style="text-align: justify;">[ebs-tab title="@type"]</p>
<p style="text-align: justify;">The <code>@type</code> attribute  is only used in the case of open variants, in which case its value is <code>"alternative"</code>. For more information, <a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">see the @type="alternative" section of the description of the &lt;seg&gt; tag</a>.</p>
[/ebs-tab]

[/ebs-tabs]

<hr style="padding-left: 30px;" />

<h3></h3>
[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]

For the <code>&lt;add&gt;</code> tag, the <code>@place</code>, <code>@hand</code>, <code>@rend</code>, and <code>@resp</code> attributes are <em>obligatory</em>. Only the <code>@type</code> attribute is optional.

[/ebs-panel-content]
[/ebs-panel]

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

[xml]

&lt;add place=&quot;margintop&quot; hand=&quot;#SB&quot; rend=&quot;pencil&quot; resp=&quot;#DVH&quot;&gt;&lt;/add&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

&nbsp;