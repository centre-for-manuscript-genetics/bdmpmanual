---
id: 628
title: '&lt;unclear&gt;'
date: '2014-08-05T16:31:56+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=628'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]

Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;

May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/delspan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;
Attributes:,none
[/table]

<hr />

<h3>What is it?</h3>
<p style="text-align: justify;">The <code>&lt;unclear&gt;</code> tag indicates an uncertain reading. Especially when you've only just started encoding, <code>&lt;unclear&gt;</code> tags are your friends. It's always better to tag something as <code>&lt;unclear&gt;</code> that you're 'only' 90% certain of, than to commit to a possibly incorrect transcription. The document will be proof-read by yourself and your colleagues many times throughout the editing process, so there is plenty of time to minimize the number of <code>&lt;unclear&gt;</code> tags later on.</p>


<hr />

<h3>What to do with...</h3>
<h5>Educated Guesses</h5>
<p style="text-align: justify;">If you can hazard an educated guess regarding the content of the unclear passage, transcribe what you think it says between <code>&lt;unclear&gt;</code> tags.</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>
<p style="text-align: justify;"><em>If you can read this sentence, except perhaps the last four words.</em></p>
<p style="text-align: justify;">Transcribe it as follows:</p>


[xml]
&lt;seg&gt;If you can read this sentence, except perhaps
&lt;unclear&gt;the last four words&lt;/unclear&gt;.&lt;/seg&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<h5>Completely illegible words</h5>
For completely illegible words, we use a series of x's in between <code>&lt;unclear&gt;</code> tags:
<ol>
	<li>x (= one illegible letter)</li>
	<li>xx (= an illegible two-letter word)</li>
	<li>xxx (= an illegible word of three letters or more)</li>
</ol>
This way, you will mainly have to count the number of words in an illegible passage, rather than their individual letters.

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<i>If you can read the first part of this sentence, but are at a loss regarding the second part.</i>
<p style="text-align: justify;">Transcribe it as follows:</p>


[xml]
&lt;seg&gt;If you can read the first part of this sentence,
&lt;unclear&gt;xxx xxx xx x xxx xxx xxx xxx xxx&lt;/unclear&gt;.&lt;/seg&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<h5>Partially readable words</h5>
Finally, if you think you can read certain letters in an otherwise illegible word, you can combine letters with x's (again: maximum 3 x's in a row) in between <code>&lt;unclear&gt;</code> tags.

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<em>Or perhaps you'll only be able to read a couple of letters in this sentence.</em>

Transcribe it as follows:

[xml]
&lt;seg&gt;&lt;unclear&gt;Or perxxx xxx'xx onxx xx axxe tx read
x xxxle of xxx xx xxis xxxe&lt;/unclear&gt;.&lt;/seg&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]