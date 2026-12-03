---
id: 604
title: '&lt;restore&gt;'
date: '2014-08-05T14:53:57+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=604'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;lb&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:, none
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">When a deletion has been restored by means of the <code>&lt;metamark&gt;</code> 'stet' in the margin, that deletion should be encoded using <code>&lt;restore&gt;</code> tags (inside the <code>&lt;del&gt;</code>  tags).</p>


<hr />
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>
<p style="text-align: justify;"><a href="/wp-content/uploads/2014/08/restore.png"><img class="aligncenter wp-image-1361 size-full" src="/wp-content/uploads/2014/08/restore.png" alt="" width="866" height="114" /></a></p>


[xml]
&lt;seg&gt;&lt;del&gt;&lt;restore&gt;Unquestioning&lt;/restore&gt;&lt;/del&gt;
&lt;add&gt;&lt;del&gt;Without asking&lt;/del&gt;&lt;/add&gt;.&lt;/seg&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[ebs-panel-footer]
NB: This example encodes the deleted words (with <code>&lt;del&gt;</code> and <code>&lt;restore&gt;</code> tags), and the deleted addition (with <code>&lt;add&gt;</code> and <code>&lt;del&gt;</code> tags), but not yet the added 'stet' in the margin. That word should be encoded using the <code>&lt;metamark&gt;</code> tag.</p>
<p style="text-align: justify;">[/ebs-panel-footer]
[/ebs-panel]</p>