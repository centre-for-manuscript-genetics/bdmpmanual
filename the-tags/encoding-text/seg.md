---
id: 371
title: '&lt;seg&gt;'
date: '2014-05-05T15:28:10+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=371'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/encoding-text/head/">head</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/encoding-text/sic/">sic</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
<p style="text-align: left;">May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/encoding-text/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/encoding-text/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/encoding-text/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/encoding-text/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/encoding-text/delSpan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingText/">floatingText</a>&gt;|&lt;<a title="&lt;lb&gt;" href="/index.php/the-tags/encoding-text/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/encoding-text/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/encoding-text/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">num</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/encoding-text/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/">seg</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/encoding-text/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #000000;">@<strong>n</strong></span><span style="color: #000000;">|@<strong>rend</strong>|@<strong>type</strong>|@<strong>version</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;seg&gt;</code> tag contains a sentence in the manuscript. To make the edition's collation and Synoptic Sentence View tools work, we give each sentence a sentence number. These numbers are derived from the module's 'base text' - usually its first edition.</p>


<hr />

<h3 style="text-align: justify;">Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@n" active="active"]
<p style="text-align: justify;">The value of the <code>@n</code> attribute starts with the manuscript's catalogue number, followed by a comma, and ends with the sentence number itself in between square brackets. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;seg n=&quot;MS-UoR-2934,[0127]&quot;&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">In the case of a sentence that eventually did not make it into the base text, take the number of the preceding sentence that did make it into the base text, add a vertical bar (<strong>|</strong>) and continue numbering:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;seg n=&quot;MS-UoR-2934,[0127|001]&quot;&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">The first number should always consist of 4 digits: (<strong>0001</strong> and so on), the second number (after the vertical bar) should always consist of 3 digits: (<strong>001</strong> and so on).</p>
[/ebs-tab]

[ebs-tab title="@rend"]
<p style="text-align: justify;">In manuscripts (not typescripts!), because we follow a more document-oriented hierarchy, we have to close all <code>&lt;seg&gt;</code> tags before moving on to the next facsimile. Whenever a sentence continues on another facsimile (e.g. from <code>"01r"</code> to <code>"02r"</code>), we link these two parts of the sentence together by using the <code>@rend</code> attribute, adding the values <code>"part1"</code> and <code>"part2"</code> (and, in the case of extremely long sentences, <code>"part3"</code>, <code>"part4"</code>, etc.). For example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]
&lt;div type=&quot;page&quot; rend=&quot;recto&quot; n=&quot;01r&quot;&gt;
	&lt;pb n=&quot;01r&quot;&gt;
	&lt;p&gt;
		&lt;seg&gt;…&lt;/seg&gt;
		&lt;seg rend=&quot;part1&quot;&gt;…&lt;/seg&gt;
	&lt;/p&gt;
&lt;/div&gt;
&lt;div type=&quot;page&quot; rend=&quot;verso&quot; n=&quot;01v&quot;&gt;&lt;/div&gt;
&lt;div type=&quot;page&quot; rend=&quot;recto&quot; n=&quot;02r&quot;&gt;
	&lt;pb n=&quot;02r&quot;&gt;
	&lt;p&gt;
		&lt;seg rend=&quot;part2&quot;&gt;…&lt;/seg&gt;
		&lt;seg&gt;…&lt;/seg&gt;
	&lt;/p&gt;
&lt;/div&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

[/ebs-tab]

[ebs-tab title="@type"]
We distinguish four types of <code>&lt;seg&gt;</code>s:
<ol>
	<li>regular sentences (without a <code>@type</code> attribute),</li>
	<li>paralipomena (<code>type="paralipomena"</code>),</li>
	<li>open variants (<code>type="alternative"</code>),</li>
	<li>transpositions (<code>type="transposition"</code>).</li>
</ol>
<h5>Paralipomena</h5>
<p style="text-align: justify;">This type of <code>&lt;seg&gt;</code> contains a loose jotting (e.g. on the left hand page). Most loose jottings do not clearly correspond to any particular sentence in the text, and therefore do not need further attributes, <strong>except</strong> if they can be linked to a certain sentence. In that case, they receive the <code>@n</code> attribute of that sentence:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;seg type=&quot;paralipomena&quot; n=&quot;MS-UoR-2934,[0034]&quot;&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">These <code>&lt;seg&gt;</code>s will be included in the Synoptic Sentence View, not declared as "version" of the sentence, but as "loose jotting" pertaining to the sentence:</p>
&nbsp;
<p style="text-align: justify;"><a href="/wp-content/uploads/2014/05/loose.png"><img class="alignnone size-full wp-image-1202" src="/wp-content/uploads/2014/05/loose.png" alt="loose" width="785" height="138" /></a></p>
<p style="text-align: justify;">When you find a <code>&lt;seg type="paralipomena"&gt;</code> that contains such a draft version of another sentence, please also add a note at the end of the sentence that explains the relation between the two sentences:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;note resp=&quot;#DVH&quot;&gt;Draft version of sentence
&lt;ref type=&quot;sentencelink&quot; target=&quot;#[0210]&quot;&gt;0210&lt;/ref&gt;.&lt;/note&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
In this example, the note will say 'Draft version of sentence 0210.', in which the sentence number will link to sentence 0210 thanks to the <code>&lt;ref&gt;</code> element.
<h5>Open variants</h5>
<p style="text-align: justify;">In case of an open variant or alternative reading, the inline variant is encoded as a <code>&lt;seg&gt;</code> with a <code>@type</code> attribute <code>"alternative"</code>. The other variant is encoded as an addition with a <code>@type</code> attribute. Both the <code>&lt;seg type="alternative"&gt;</code> and the <code>&lt;add type="alternative"&gt;</code> need an <code>xml:id</code>. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]
<pre><a href="/wp-content/uploads/2014/09/open.png"><img class="aligncenter wp-image-1355 size-full" src="/wp-content/uploads/2014/09/open.png" alt="" width="791" height="115" /></a></pre>

[xml]
That is &lt;seg type=&quot;alternative&quot; xml:id=&quot;alt1&quot;&gt;an easy thing to say&lt;/seg&gt;
&lt;add place=&quot;supralinear&quot; xml:id=&quot;alt2&quot; type=&quot;alternative&quot;&gt;soon said&lt;/add&gt;.
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<h5>Transpositions</h5>
<p style="text-align: justify;">A transposition takes place when the author indicates that the order of two scraps of text have to switch places. In this case, each 'scrap' will need a <code>@type="transposition"</code> attribute, and a unique <code>@xml:id</code>. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]
<pre><a href="/wp-content/uploads/2014/09/transp.png"><img class="aligncenter wp-image-1363 size-full" src="/wp-content/uploads/2014/09/transp.png" alt="" width="659" height="132" /></a></pre>

[xml]
&lt;seg type=&quot;transposition&quot; xml:id=&quot;trans1&quot;&gt;It is&lt;/seg&gt;
&lt;seg type=&quot;transposition&quot; xml:id=&quot;trans2&quot;&gt;perhaps&lt;/seg&gt; something breaking,
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">Don't be alarmed if the transposition is not immediately visualized: this visualization will only occur when we have declared the <code>@xml:id</code>s for transposition in the header. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;listTranspose&gt;
	&lt;transpose&gt;
		&lt;ptr target=&quot;#trans2&quot;/&gt;
		&lt;ptr target=&quot;#trans1&quot;/&gt;
	&lt;/transpose&gt;
&lt;/listTranspose&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

[/ebs-tab]
[ebs-tab title="@version"]
<p style="text-align: justify;">If a document contains more than one occurrence of a sentence (e.g. there are two occurrences of sentence <code>[0127]</code>), these will be ordered in the Synoptic Sentence View following their documentary order. A version of sentence <code>[0127]</code> on page <code>49v</code> will be placed before a version on page <code>50r</code>. If this order in your opinion does not match the order in which they were chronologically written, you can add a <code>@version</code> attribute, making this correct chronological order explicit. The <code>&lt;seg&gt;</code> on page <code>50r</code> would have <code>&lt;seg version="1"&gt;</code> and the <code>&lt;seg&gt;</code> on page <code>49v</code> would have <code>&lt;seg version="2"&gt;</code>:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]

&lt;pb n=&quot;49v&quot;/&gt;
&lt;p&gt;
		&lt;seg n=&quot;0127&quot; version=&quot;02&quot;&gt;A newer version.&lt;/seg&gt;
&lt;/p&gt;

&lt;pb n=&quot;50r&quot;/&gt;
&lt;p&gt;
	&lt;seg n=&quot;0127&quot; version=&quot;01&quot;&gt;An older version&lt;/seg&gt;
&lt;/p&gt;

[/xml]

[/ebs-panel-content]
[/ebs-panel]

[/ebs-tab]
[/ebs-tabs]

<hr />

<h3 style="text-align: justify;">Spacing</h3>
<p style="text-align: justify;">To make all the of the edition's tools and functionalities work properly, we have to follow these rules for spacing within <code>&lt;seg&gt;</code> tags:</p>
<p style="padding-left: 30px;"><em>1. Please put the spaces in between sentences in between the <code>&lt;seg&gt;</code> tags:</em></p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]

&lt;seg&gt;First Sentence.&lt;/seg&gt; &lt;seg&gt;Second Sentence.&lt;/seg&gt;

[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="padding-left: 30px;"><em>2. It's OK to take a new line for every <code>&lt;seg&gt;</code>, but please leave a space after every closed <code>&lt;seg&gt;</code>:</em></p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;seg&gt;First sentence.&lt;/seg&gt; (&lt;= one space)
&lt;seg&gt;Second sentence.&lt;/seg&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="padding-left: 30px;"><em>3. When a sentence runs over two pages, this is encoded as such:</em></p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;div n=&quot;79r&quot;&gt;
	&lt;seg rend=&quot;part1&quot;&gt;First part of sentence, &lt;/seg&gt;
&lt;/div&gt;
&lt;div n=&quot;80r&quot;&gt;
	&lt;seg rend=&quot;part2&quot;&gt;Second part of sentence.&lt;/seg&gt;
&lt;/div&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

These two <code>&lt;seg&gt;</code>'s will later be turned into one for the Synoptic Sentence View.
<p style="text-align: justify;">[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important![/ebs-panel-header]
[ebs-panel-content]
Please remember to put an extra space after the last word of <code>"part1"</code> (here: 'sentence,'). If you don't, there will be no space between those words in the Synoptic Sentence View.[/ebs-panel-content]
[/ebs-panel]</p>