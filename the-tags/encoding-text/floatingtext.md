---
id: 671
title: '&lt;floatingText&gt;'
date: '2014-08-06T10:29:32+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=671'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/EncodingManual/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;body&gt;" href="/EncodingManual/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;del&gt;" href="/EncodingManual/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/EncodingManual/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;head&gt;" href="/EncodingManual/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/EncodingManual/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/EncodingManual/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/EncodingManual/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/EncodingManual/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;p&gt;" href="/EncodingManual/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/EncodingManual/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/EncodingManual/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/EncodingManual/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/EncodingManual/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/EncodingManual/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/EncodingManual/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;body&gt;" href="/EncodingManual/the-tags/encoding-text/body/">body</a>&gt;
Attributes:,<span style="color: #000000;">none</span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">At the <a title="BDMP" href="http://www.beckettarchive.org">BDMP</a>, we only use the <code>&lt;floatingText&gt;</code> tag to indicate archive numbers that were written (or stamped) on the document by an archivist, rather than the author. For more information on how page numbers (written on the document by the author) should be encoded, <a title="&lt;num&gt;" href="/EncodingManual/the-tags/encoding-text/num/">please refer to the &lt;num&gt; element</a>.</p>


<hr />

<h3>Important</h3>
The <code>&lt;floatingText&gt;</code> element should always contain a <code>&lt;body&gt;</code> element as its direct child, which in turn should contain a <code>&lt;p&gt; </code>element as its direct child.

<span style="text-decoration: underline;">For example:</span>

[xml]
&lt;floatingText&gt;&lt;body&gt;&lt;p&gt;MS 1227/7/7/1&lt;/p&gt;&lt;/body&gt;&lt;floatingText&gt;
[/xml]

&nbsp;