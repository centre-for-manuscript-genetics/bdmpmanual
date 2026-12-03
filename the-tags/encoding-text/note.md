---
id: 439
title: '&lt;note&gt;'
date: '2014-08-04T09:30:00+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=439'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/index.php/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date/&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/index.php/the-tags/encoding-text/front/">front</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;text&gt;" href="/index.php/the-tags/encoding-text/text/">text</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor/&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #2ea2cc;">@<strong>resp</strong></span>|@<strong>type</strong>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;note&gt;</code> tag contains an editorial note, for instance for identifying intertextual references. When they are used, they are standardized as much as possible, following a specific textual pattern.</p>
<p style="text-align: justify;">[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!
[/ebs-panel-header]
[ebs-panel-content]
In the past, the <code>&lt;note&gt;</code> tag was also used to indicate spelling errors, through so-called 'sic-notes'. This practice has recently been updated, however, and we now use a <code>&lt;choice&gt;</code> element with <code>&lt;sic&gt;</code> and <code>&lt;corr&gt;</code> children to generate 'sic-notes' automatically (and make them both searchable). For more information on how to identify spelling errors, <a href="/index.php/the-tags/encoding-text/choice/">please refer to the &lt;choice&gt; element</a>.
[/ebs-panel-content]
[/ebs-panel]</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@resp" active="active"]</p>
<p style="text-align: justify;">The value of the <code>@resp</code> attribute contains the initials of the person who made the annotation. These initials must always be preceded by a hashtag (<code>#</code>) because it refers back to an entity that has been declared in the <code>&lt;teiHeader&gt;</code> - see also: <a title="@xml:id" href="/index.php/general-remarks/special-case-xmlid/">'Special Case: @xml:id'</a>. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;note resp=&quot;#DVH&quot;&gt;This note was annotated by Dirk Van Hulle&lt;/note&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
[/ebs-tab]
[ebs-tab title="@type"]
<p style="text-align: justify;">The @type attribute is <em>only</em> used to indicate intertextual references, to facilitate intertextual searches. For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]
&lt;note type=&quot;intertextual&quot;&gt;This note exposes an intertextual
reference in the text.&lt;/note&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
[/ebs-tab]
[/ebs-tabs]

<hr />

<h3>A note on comments</h3>
<p style="text-align: justify;">While you are transcribing, it may sometimes be useful to leave a comment in your transcription, either for yourself (as a reminder of a problem that needs to be solved later on), or for others (for example to mark a particularly difficult passage in the transcription, that should receive extra attention by proof-readers). To do so, please do not use the <code>&lt;note&gt;</code> element, as that element is <strong>only used for editorial notes</strong>, which will be made visible in the edition when it is published. Instead, it is better to use so-called '<strong>comment markers</strong>' that tell the computer that its content needs to be ignored when the XML-file is being processed.</p>
<p style="text-align: justify;">In XML, a comment opens with <code>&lt;!--</code> and ends with <code>--&gt;</code>. If you want to use this feature to leave specific question for our technical assistant Vincent Neyt, it's best to start your comment with <code>&lt;!--VINCENT:</code> so we can find it even more quickly. Also, it is considered good practice to end your comment with your initials, so we can remember who left the comment if the file needs to change hands a few times before its problem can be solved. For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]</p>
[ebs-panel-content]

[xml]

&lt;!--VINCENT: Did I transcribe this passage correctly? //WD --&gt;

[/xml]

[/ebs-panel-content]
[/ebs-panel]