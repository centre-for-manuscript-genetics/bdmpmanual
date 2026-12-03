---
id: 476
title: '&lt;lb/&gt;'
date: '2014-08-04T16:03:07+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=476'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/index.php/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/index.php/the-tags/encoding-text/front/">front</a>&gt;&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/encoding-text/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/encoding-text/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/encoding-text/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;text&gt;" href="/index.php/the-tags/encoding-text/text/">text</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,none (empty element)
Attributes:,<span style="color: #2ea2cc;">@<strong>rend</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;lb/&gt;</code> element is an empty element that marks a line break, and so we put one at the end of every typographic line in the document. The differences between our different types of line breaks allow some of these line breaks to be made visible in some of the edition's views, while remaining invisible in others. Please note that the word 'line' in 'line break' does not refer to <em>verse lines</em>. Verses should be tagged using the <a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/"><code>&lt;l&gt;</code></a> element, not the <code>&lt;lb/&gt;</code> element.</p>

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@rend" active="active"]</p>
<p style="text-align: justify;">We distinguish 3 types of <code>&lt;lb/&gt;</code>s:</p>

<ol>
	<li><strong>hard returns</strong> for all views (without a <code>@rend</code> attribute),</li>
	<li><strong>soft returns</strong> for the image/text view (<code>@rend="it"</code>),</li>
	<li>and <strong>hyphenated soft returns</strong> (<code>@rend="-it"</code>).</li>
</ol>
<h5><strong>Hard returns</strong></h5>
<p style="text-align: justify;">This tag is reserved for those rare cases where the author has clearly broken off a line for his own reasons, rather than being obliged to do so because of the document's limited dimensions. It is not necessary, however, to put such a bare <code>&lt;lb/&gt;</code> at the end of each paragraph: in those cases, closing the <code>&lt;p&gt;</code> tag will suffice.</p>
<p style="text-align: justify;">An example of this could be a prose passage with some lines of dialogue. Each "turn" in the dialog is not a paragraph in itself, there are  <code>&lt;lb/&gt;</code> tags between turns to encode the hard return.</p>

<h5><strong>Soft returns</strong></h5>
<p style="text-align: justify;">The letters of the <code>@rend</code> attribute's value stand for 'image/text', meaning that the line break is to be visualized in the 'image/text' view, but not in the 'text' view. This is the most current type of line break, that takes place every time the author reaches the end of a line, and continues to write on the next one.</p>

<h5><strong>Hyphenated soft returns</strong></h5>
<p style="text-align: justify;">In those cases of <code>@rend="it"</code> where the author splits a word in two, using a hyphen, we use the <code>"-it"</code> value. This way, the word will be hyphenated in the 'image-text' view, but merged back together in the 'text' view.</p>
[/ebs-tab]
[/ebs-tabs]

<hr />

<h3>Special Cases</h3>
<h5>The hyphen is part of the word</h5>
<p style="text-align: justify;">When the hyphen at the end of the line is part of the word or phrase itself (such as in the French phrase: "c'est-à-dire"), we hardcode the hyphen, and end the line with a regular <code>@rend="it"</code> line break. This way, the hyphen will be visible in both the 'text' view and the 'image/text' view. Please make sure not to write a space before or after the line break in those cases.</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

[xml highlight="3"]

c'est-&lt;lb rend=&quot;it&quot;&gt;à-dire

is CORRECT
[/xml]

<em>while</em>:

[xml highlight="3"]

c'est-&lt;lb rend=&quot;it&quot;&gt; à-dire

is INCORRECT

[/xml]

[/ebs-panel-content]
[/ebs-panel]
<h5>The end of the sentence coincides with the end of a line</h5>
<p style="text-align: justify;">In those cases where the end of the sentence and the end of the line are one and the same, please put the <code>&lt;lb/&gt;</code> tag inside the <a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/"><code>&lt;seg&gt;</code></a> tag, as this will make sure that the line break will be visible in the 'image/text' view. For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]

&lt;seg&gt;This sentence ends at the end of the line&lt;lb rend=&quot;it&quot;/&gt;&lt;/seg&gt;

[/xml]

[/ebs-panel-content]
[/ebs-panel]

<hr />

<h3>Spacing</h3>
We recommend you to transcribe the manuscript as follows:
<ol>
	<li>transcribe a line of text,</li>
	<li>leave a space,</li>
	<li>put in the linebreak,</li>
	<li>take a hard return (or two),</li>
	<li>and continue coding on the next line:</li>
</ol>
[ebs-panel style="panel-info"]

[ebs-panel-content]

[xml]
&lt;p&gt;&lt;seg&gt;An example sentence.&lt;/seg&gt; &lt;seg&gt;A se&lt;lb rend=&quot;-it&quot;/&gt;

cond sentence.&lt;/seg&gt; &lt;seg&gt;Followed by a third &lt;lb rend=&quot;it&quot;/&gt;

sentence, that ends exactly at the line break.&lt;lb rend=&quot;it&quot;/&gt;

&lt;/seg&gt; &lt;seg&gt;And then a last one.&lt;seg&gt;&lt;/p&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">Our basic principle applies: if you leave out all of the tags and hard returns, you will have a normally spaced text.</p>
<p style="text-align: justify;">An other option (that makes it a little easier to encode, but a little harder to compare your transcription with the manuscript) would be to use a hard return for every <code>&lt;seg&gt;</code>, rather than after every <code>&lt;lb/&gt;</code>. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;p&gt;
&lt;seg&gt;An example sentence.&lt;/seg&gt;
&lt;seg&gt;A se&lt;lb rend=&quot;-it&quot;/&gt;cond sentence.&lt;/seg&gt;
&lt;seg&gt;Followed by a third &lt;lb rend=&quot;it&quot;/&gt;sentence, that ends exactly at the line break.&lt;lb rend=&quot;it&quot;/&gt;&lt;/seg&gt;
&lt;seg&gt;And then a last one.&lt;seg&gt;
&lt;/p&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">Of course, you don't <em>have</em> to take a hard return after every <code>&lt;lb/&gt;</code> <em>or</em> <a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/"><code>&lt;seg&gt;</code></a>, you can also transcribe the text on a single line of code. For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]
&lt;p&gt;&lt;seg&gt;An example sentence.&lt;/seg&gt; &lt;seg&gt;A se&lt;lb rend=&quot;-it&quot;/&gt;cond sentence.&lt;/seg&gt; &lt;seg&gt;Followed by a third &lt;lb rend=&quot;it&quot;/&gt;sentence, that ends exactly at the line break.&lt;lb rend=&quot;it&quot;/&gt;&lt;/seg&gt; &lt;seg&gt;And then a last one.&lt;seg&gt;&lt;/p&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">However, this makes your transcription very difficult to read, both for human readers, <em>and for computers</em>: an XML document that uses fewer hard returns will take longer to load than a document that uses more of them.</p>