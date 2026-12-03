---
id: 454
title: '&lt;pb/&gt;'
date: '2014-08-04T14:58:38+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=454'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/index.php/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingText/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/index.php/the-tags/encoding-text/front/">front</a>&gt;&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;text&gt;" href="/index.php/the-tags/encoding-text/text/">text</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,none (empty element)
Attributes:,<span style="color: #2ea2cc;"><strong>@n</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;pb/&gt;</code> element is an empty element that marks a page break. We put it at the beginning of every manuscript page, to mark the beginning of the page.</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@n" active="active"]
<p style="text-align: justify;">The value of the <code>@n</code> attribute starts with minimally two digits that represent the page number, followed by 'r' for recto or 'v' for verso.</p>
For example:

&nbsp;

[xml]
&lt;pb n=&quot;02r&quot;/&gt;
[/xml]

[/ebs-tab]

[/ebs-tabs]