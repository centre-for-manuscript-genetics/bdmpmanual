---
id: 638
title: '&lt;metamark&gt;'
date: '2014-08-06T09:41:08+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=638'
---

<h3>Validation Information:</h3>
[table border="1" colwidth="115"]

Rules,Values

Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;back&gt;" href="/index.php/the-tags/encoding-text/back/">back</a>&gt;|&lt;<a title="&lt;body&gt;" href="/index.php/the-tags/encoding-text/body/">body</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;div&gt;" href="/index.php/the-tags/encoding-text/div/">div</a>&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingText/">floatingText</a>&gt;|&lt;<a title="&lt;front&gt;" href="/index.php/the-tags/encoding-text/front/">front</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/encoding-text/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;

May contain:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;choice&gt;" href="/index.php/the-tags/choice/">choice</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/delspan/">delSpan</a>/&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/encoding-text/l/">l</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/encoding-text/p/">p</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/pb/">pb</a>/&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/encoding-text/stamp/">stamp</a>&gt;|&lt;<a title="&lt;sp&gt;" href="/index.php/the-tags/encoding-text/sp/">sp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;
Attributes:,<span style="color: #000000;">@<strong>function</strong></span>
[/table]

<hr />

<h3>What is it?</h3>
<p style="text-align: justify;">The <code>&lt;metamark&gt;</code> element contains a graphic or written sign, that indicates how the text should be written (rather than forming part of the actual text). This includes 'stet'-markings (as a way of undoing a cancelation - <a title="&lt;restore&gt;" href="/index.php/the-tags/encoding-text/restore/">see also &lt;restore&gt;</a>), or letters or other signs that indicate where a piece of text (e.g. written on the facing leaf) should be inserted.</p>


<hr />

<h3>Attributes</h3>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@function" active="active"]
<p style="text-align: justify;">We only use the <code>@function</code> attribute for <code>metamarks</code> that are pagenumbers. In those cases, the <code>@function="pagenumber"</code>, and the page number itself should be surrounded by <code>&lt;num&gt;</code> tags. For more information, <a title="&lt;num&gt;" href="/index.php/the-tags/encoding-text/num/">see the &lt;num&gt; element</a>.</p>
[/ebs-tab]

[/ebs-tabs]

<hr />

<h3>What to do with...</h3>
<h5>words, letters, numbers, etc.</h5>
<p style="text-align: justify;">If the <code>&lt;metamark&gt;</code> consists of readable words (or letters), those words should be transcribed within the <code>&lt;metamark&gt;</code> tags.</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/metamark3.png"><img class="aligncenter wp-image-1357 size-full" src="/wp-content/uploads/2014/08/metamark3.png" alt="" width="766" height="168" /></a><a href="/index.php/wp-content/uploads/2014/08/metamark3.png">
</a>

[xml]
&lt;seg&gt;assented at last to an old &lt;del&gt;&lt;restore&gt;thing&lt;/restore&gt;&lt;/del&gt;
&lt;add&gt;&lt;del&gt;situation&lt;/del&gt;&lt;/add&gt;&lt;metamark&gt;stet&lt;/metamark&gt;.&lt;/seg&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>

<h5 style="text-align: justify;">symbols</h5>
<p style="text-align: justify;">If the <code>&lt;metamark&gt;</code> consists of a symbol rather than of words, letters, or numbers, the corresponding entity should be transcribed within the <code>&lt;metamark&gt;</code> tags. A good example of this type of metamark is the 'deleatur' - a sign that proofreaders use to indicate passages that are to be deleted from the proofs.  In Beckett's manuscripts, you'll sometimes see this sign in this form:</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/deleatur.png"><img class="aligncenter wp-image-1388 size-full" src="/wp-content/uploads/2014/08/deleatur.png" alt="" width="764" height="143" /></a>
<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">Because the typographical sign used to represent this proofreading symbol is the 'deleatur' or '<span style="font-family: arial;">₰</span>', we transcribe it as follows:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]</p>
[ebs-panel-content]

[xml]
&lt;metamark&gt;&amp;#8368;&lt;metamark&gt;
[/xml]

[/ebs-panel-content]

[/ebs-panel]
<p style="text-align: justify;">In Beckett's case, the most common <code>&lt;metamark&gt;</code> is an insertion mark that looks like this:</p>
<a href="/wp-content/uploads/2014/08/metamark4.png"><img class="aligncenter wp-image-1358 size-full" src="/wp-content/uploads/2014/08/metamark4.png" alt="" width="34" height="48" /></a>
<p style="text-align: justify;">After a long search (and after reading <a title="PETITE HISTOIRE DES SIGNES DE CORRECTION TYPOGRAPHIQUE" href="http://cahiers.gutenberg.eu.org/cg-bin/article/CG_1998___31_45_0.pdf">an especially useful article on the matter by Jacques André</a>), we've found found the right entity for it. It's called the 'caret insertion point', and the entity that represents it is: <code>&amp;#8257;</code>. So the sign is transcribed as follows:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]</p>
[ebs-panel-content]

[xml]
&lt;metamark&gt;&amp;#8257;&lt;/metamark&gt;
[/xml]

[/ebs-panel-content]

[/ebs-panel]

For more information on which entities to use to represent which symbols, <a title="Entities" href="/index.php/general-remarks/entries/">see 'Entities'</a>.

<hr />

[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important!

[/ebs-panel-header]
[ebs-panel-content]

Finally, most <code>&lt;metamark&gt;</code>s should also be accompanied by an explanatory <code>&lt;note&gt;</code>.

[/ebs-panel-content]
[/ebs-panel]

[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]

<a href="/wp-content/uploads/2014/08/metamark6.png"><img class="aligncenter wp-image-1359 size-full" src="/wp-content/uploads/2014/08/metamark6.png" alt="" width="721" height="101" /></a><a href="/index.php/wp-content/uploads/2014/08/metamark6.png">
</a>

[xml]
&lt;metamark&gt;&amp;#10003;&lt;/metamark&gt; &lt;note&gt; There is a tick in the left
margin, presumably to confirm the transposition of the letters
'aw' in 'Alawys', which is indicated by the standard transposition
symbol.&lt;/note&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[ebs-panel-footer]</p>
<p style="text-align: justify;">NB: As a general rule, a user reading the linear transcription should get a good description of the <code>&lt;metamark&gt;</code> and what it signifies in the <code>&lt;note&gt;</code>, i.e. without having to check the facsimile.</p>
<p style="text-align: justify;">[/ebs-panel-footer]
[/ebs-panel]</p>
<p style="text-align: justify;"></p>