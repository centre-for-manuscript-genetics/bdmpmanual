---
id: 497
title: '&lt;hi&gt;'
date: '2014-08-04T17:36:15+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=497'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;lb&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #2ea2cc;">@<strong>rend</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;hi&gt;</code> element marks a passage that was highlighted in the original document (in most cases by the author).</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@rend" active="active"]</p>
<p style="text-align: justify;">We distinguish 9 different types of highlights:</p>

<ol style="text-align: justify;">
	<li>italics (<code>rend="i"</code>)</li>
	<li>bold (<code>rend="b"</code>)</li>
	<li>boxed (<code>rend="boxed"</code>)</li>
	<li>circled (<code>rend="circled"</code>)</li>
	<li>connected (<code>rend="connect"</code>)</li>
	<li>doubly connected (<code>rend="updownconnect"</code>)</li>
	<li>indented (<code>rend="indented"</code>)</li>
	<li>superscript (<code>rend="sup"</code> - ONLY if distinct from a supralinear <code>&lt;add&gt;</code>)</li>
	<li>underlined (<code>rend="u"</code>)</li>
</ol>
<p style="text-align: justify;">If you notice a type of highlight that does not fall under any of these types, please let us know; this list can always be expanded, if the documentary evidence warrants it.</p>
<p style="text-align: justify;">[/ebs-tab]
[/ebs-tabs]</p>


<hr />

<h3>Examples of less frequent highlights</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="boxed" active="active"]

The value <code>"boxed"</code> is used whenever a (square) box is drawn around the text.

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/boxed.png"><img class="aligncenter wp-image-1340 size-full" src="/wp-content/uploads/2014/08/boxed.png" alt="" width="255" height="84" /></a>

[xml]

&lt;hi rend=&quot;boxed&quot;&gt;Ussy 20.5.49&lt;/hi&gt;

[/xml]

[/ebs-panel-content]
[ebs-panel-footer]

NB: to complete this transcription, the date in this example should also be encoded using the <code>&lt;date&gt;</code> tag.

[/ebs-panel-footer]
[/ebs-panel]

[/ebs-tab]

[ebs-tab title="circled"]

The value <code>"circled"</code> is used whenever a more rounded box is drawn around the text.

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/circled.png"><img class="aligncenter wp-image-1341 size-full" src="/wp-content/uploads/2014/08/circled.png" alt="" width="238" height="116" /></a>

[xml]

&lt;hi rend=&quot;circled&quot;&gt;Dieu&lt;/hi&gt;

[/xml]

[/ebs-panel-content]
[ebs-panel-footer]
<p style="text-align: justify;">NB: The fact that this highlighted piece of text is deleted should also be encoded by means of a <code>&lt;del&gt;</code> tag. In this case, the <code>&lt;del&gt;</code> tag would be placed <em>outside</em> the <code>&lt;hi&gt;</code> tags, and <em>not inside</em> them, because the circle itself has been deleted as well.</p>
<p style="text-align: justify;">[/ebs-panel-footer]
[/ebs-panel]</p>
[/ebs-tab]
[ebs-tab title="connected"]
<p style="text-align: justify;">The value <code>"connect"</code> is used when an added hyphen is used to delete the space between two words. In this case, the <code>&lt;hi&gt;</code> tags should be placed around the deleted space.</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]
<a href="/wp-content/uploads/2014/08/connect.png"><img class="aligncenter wp-image-1342 size-full" src="/wp-content/uploads/2014/08/connect.png" alt="" width="169" height="91" /></a>

[xml]

for&lt;hi rend=&quot;connect&quot;&gt; &lt;/hi&gt;ever

[/xml]

[/ebs-panel-content]
[/ebs-panel][/ebs-tab]
[ebs-tab title="doubly connected"]
<p style="text-align: justify;">The value <code>"updownconnect"</code> is used in the same way as the <code>"connect"</code> value, with the difference that the space is now deleted by means of two hyphens.</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/updownconnect.png"><img class="aligncenter wp-image-1343 size-full" src="/wp-content/uploads/2014/08/updownconnect.png" alt="" width="205" height="81" /></a>

[xml]

some&lt;hi rend=&quot;updownconnect&quot;&gt; &lt;/hi&gt;one,

[/xml]

[/ebs-panel-content]
[/ebs-panel]

[/ebs-tab]

[ebs-tab title="indented"]
<p style="text-align: justify;">The value <code>"indented"</code> is used when a larger space is left between two words (or signs) than strictly necessary. You can use the values <code>"indented"</code>, <code>"indented2"</code>, <code>"indented3"</code>, or <code>"indented4"</code>, and see which indent approximates the relative length of the actual whitespace best. Using a series of 'spaces' instead of the <code>&lt;hi rend="indent"&gt;</code> tag does not work, because the XSLT will normalize all excessive spaces in the visualization.</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:

[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/indented.png"><img class="aligncenter wp-image-1344 size-full" src="/wp-content/uploads/2014/08/indented.png" alt="" width="648" height="73" /></a>

[xml]

Naples, or &lt;hi rend=&quot;indented&quot;&gt;?&lt;/hi&gt;. The

[/xml]

[/ebs-panel-content]
[/ebs-panel]
[/ebs-tab]
[/ebs-tabs]