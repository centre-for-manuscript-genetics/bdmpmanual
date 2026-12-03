---
id: 611
title: '&lt;choice&gt;'
date: '2014-08-05T15:30:55+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=611'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:, none
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;choice&gt;</code> element groups one or more alternative encodings for the same piece of text together. We only use it to encode obvious spelling errors in the documents. The original error will be encoded in its first direct child: the <code>&lt;sic&gt;</code> element, while the corrected version will be encoded in <code>&lt;choice&gt;</code>'s second direct child: the <code>&lt;corr&gt;</code> element. As such, the <code>&lt;choice&gt;</code> element links the error and correction together.</p>


<hr />
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>
<p style="text-align: justify;"><a href="/wp-content/uploads/2014/08/choice.png"><img class="aligncenter wp-image-1346 size-full" src="/wp-content/uploads/2014/08/choice.png" alt="" width="589" height="94" /></a></p>


[xml]
But what &lt;choice&gt;&lt;sic&gt;where&lt;/sic&gt;&lt;corr&gt;were&lt;/corr&gt;&lt;/choice&gt; my...
[/xml]

[/ebs-panel-content]
[ebs-panel-footer]
<p style="text-align: justify;">NB: for more information on the <code>&lt;sic&gt;</code> element: see <a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">&lt;sic&gt;</a>; for more information on the <code>&lt;corr&gt;</code> element: see <a title="&lt;corr&gt;" href="/index.php/the-tags/encoding-text/corr/">&lt;corr&gt;</a>.</p>
[/ebs-panel-footer]
[/ebs-panel]