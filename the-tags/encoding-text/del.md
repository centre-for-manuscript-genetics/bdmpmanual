---
id: 521
title: '&lt;del&gt;'
date: '2014-08-05T09:07:45+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=521'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]

Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;

May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/delspan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #2ea2cc;">@<strong>hand</strong></span>|<span style="color: #2ea2cc;">@<strong>rend</strong></span>|<span style="color: #2ea2cc;">@<strong>resp</strong></span>|<span style="color: #2ea2cc;">@<strong>type</strong></span>
[/table]

<hr />

<h3>What is it?</h3>
<p style="text-align: justify;">The <code>&lt;del&gt;</code> tag marks text that has been deleted in the by the author (scribe, proofreader, editor, etc.)</p>


<hr />

<h3>Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@type" active="active"]

We distinguish 4 different types of deletions:
<ol>
 	<li><strong>crossed out</strong> text (<code>type="crossedOut"</code>),</li>
 	<li><strong>overwritten</strong> text (<code>type="overwritten"</code>),</li>
 	<li><strong>instant</strong> corrections (<code>type="instantcorrection"</code>)</li>
 	<li>and text that was marked for deletion by <strong>underlining</strong> (<code>type="underlined"</code>).</li>
</ol>
[/ebs-tab]
[ebs-tab title="@hand"]
<p style="text-align: justify;">The <code>@hand</code> attribute indicates the author of the addition. At the moment we distinguish between three different hands:</p>

<ol>
 	<li>handwritten deletions marked by Samuel Beckett (<code>hand="#SB"</code>),</li>
 	<li>typewritten deletions marked by <em>anyone</em> - including Samuel Beckett (<code>hand="#typist"</code>),</li>
 	<li>handwritten deletions <em>not</em> marked by Samuel Beckett (<code>hand="#unknown"</code>).</li>
</ol>
<p style="text-align: justify;">Please remember to start each <code>@hand</code> value with a hashtag (see: <a title="Special Case: @xml:id" href="/index.php/general-remarks/special-case-xmlid/">'Special Case: xml:id'</a>). For those rare cases where a handwritten deletion was not marked by Samuel Beckett and you <em>do know</em> <em>who wrote it</em>, start the value with a hashtag, followed by that person's initials. Make sure you also leave a <code>&lt;!--VINCENT: --&gt;</code> comment (see: <a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">&lt;note&gt;</a>) that mentions that person's full name, so we can easily find it and declare it in the <code>&lt;teiHeader&gt;</code>.</p>
<p style="text-align: justify;">[/ebs-tab]</p>
[ebs-tab title="@rend"]
<p style="text-align: justify;">The <code>@rend</code> attribute indicates the writing tool used to mark the deletion. At the moment we distinguish between 5 different writing tool renditions:</p>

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
<p style="text-align: justify;">The <code>@resp</code> attribute indicates the person responsible for the deletion's transcription, and its value consists of a hashtag (<strong>#</strong>), followed by the transcriber's initials. Please use your own initials when transcribing a text, or correcting someone else's tags.</p>
<p style="text-align: justify;">[/ebs-tab]
[/ebs-tabs]</p>


<hr style="padding-left: 30px;" />

[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]

For the <code>&lt;del&gt;</code> tag, the <code>@type</code>, <code>@hand</code>, <code>@rend</code>, and <code>@resp</code> attributes are <em>obligatory</em>.

[/ebs-panel-content]
[/ebs-panel]

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

[xml]

&lt;del type=&quot;crossedOut&quot; hand=&quot;#SB&quot; rend=&quot;pencil&quot; resp=&quot;#DVH&quot;&gt;&lt;/del&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]