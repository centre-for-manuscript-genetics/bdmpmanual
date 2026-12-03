---
id: 676
title: '&lt;handShift/&gt;'
date: '2014-08-06T11:27:42+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=676'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,none (empty element)
Attributes:,<span style="color: #2ea2cc;">@<strong>new</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">A  <code>&lt;handShift/&gt;</code> element marks a place in the document where a change in the writing tool indicates that a previous writing session has ended, and a new session has begun.</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@new" active="active"]</p>
<p style="text-align: justify;">The value of the <code>@new</code> attribute refers to the new writing tool that is being used. It starts with a hashtag (<strong>#</strong>), which is followed by the writing tool. For a list of the writing tools the <a title="BDMP" href="http://www.beckettarchive.org">BDMP</a> currently distinguishes, please refer to the values of the <code>@rend</code> attribute <a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">of the &lt;del&gt; element</a>, <a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">or of the &lt;add&gt; element</a>.</p>
<p style="text-align: justify;">[/ebs-tab]</p>
[/ebs-tabs]

<hr />
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>
<a href="/wp-content/uploads/2014/08/handshift.png"><img class="aligncenter wp-image-1353 size-full" src="/wp-content/uploads/2014/08/handshift.png" alt="" width="866" height="51" /></a>

[xml]

tell, it's not particular. &lt;handShift new=&quot;#red ink&quot;/&gt;But let us go back

[/xml]

[/ebs-panel-content]
[/ebs-panel]