---
id: 872
title: '&lt;sourceDesc&gt;'
date: '2014-08-11T11:43:44+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=872'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;<a title="&lt;fileDesc&gt;" href="/index.php/the-tags/encoding-header/filedesc/">fileDesc</a>&gt;
May contain:,&lt;<a title="&lt;bibl&gt;" href="/index.php/the-tags/encoding-header/sourceDesc/#bibl">bibl</a>&gt;
Attributes:, none<span style="color: #2ea2cc;"><b> </b></span>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;sourceDesc&gt;</code> element describes the source document, which is detailed in its child tag <code>&lt;bibl&gt;</code>.</p>


<hr />

<h3 style="text-align: justify;">Sub-elements:</h3>
<a name="bibl"></a>
<h5>&lt;bibl&gt;</h5>
In our case, the &lt;bibl&gt; element contains the actual description of the source. For example:

[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
&lt;sourceDesc&gt;
	&lt;bibl&gt;abbreviated in the Manuscript Chronology as EN1&lt;lb/&gt;&lt;lb/&gt;
    &quot;Written in blue and red inks in three notebooks. Each notebook has, in Beckett's hand, the title, number of the notebook, and the note, 'original manuscript of the author's translation'. The second notebook has the additional phrase (title?) 'Beyond words?' The last manuscript page of the third notebook bears the inscription: 'This is the original MS of my translation of L'Innommable / For my friend Jake Schwartz, / with my best wishes. / Samuel Beckett / March 1958.'&quot;&lt;lb/&gt;&lt;lb/&gt;
	Lake, Carlton, ed. (1984), &lt;hi rend=&quot;i&quot;&gt;No Symbols Where None Intended: A Catalogue of Books, Manuscripts and Other Material Relating to Samuel Beckett in the Collections of the Humanities Research Center&lt;/hi&gt; (Austin: Humanities Research Center), p. 62, item 112&lt;/bibl&gt;
&lt;/sourceDesc&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]