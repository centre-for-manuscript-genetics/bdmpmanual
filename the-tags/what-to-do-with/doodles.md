---
id: 1023
title: Doodles
date: '2014-09-06T10:08:24+00:00'
author: 'Vincent Neyt'
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/?page_id=1023'
---

<h3 style="text-align: justify;">Validation Information:</h3>
<p style="text-align: justify;">[table border="1" colwidth="115"]</p>
<p style="text-align: justify;">Rules,Values</p>
<p style="text-align: justify;">Contained by:,&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/add/">add</a>&gt;|&lt;<a title="&lt;add&gt;" href="/index.php/the-tags/encoding-text/corr/">corr</a>&gt;|&lt;<a title="&lt;date&gt;" href="/index.php/the-tags/date/">date</a>&gt;|&lt;<a title="&lt;del&gt;" href="/index.php/the-tags/del/">del</a>&gt;|&lt;<a title="&lt;head&gt;" href="/index.php/the-tags/head/">head</a>&gt;|&lt;<a title="&lt;hi&gt;" href="/index.php/the-tags/hi/">hi</a>&gt;|&lt;<a title="&lt;l&gt;" href="/index.php/the-tags/l/">l</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;num&gt;" href="/index.php/the-tags/num/">num</a>&gt;|&lt;<a title="&lt;p&gt;" href="/index.php/the-tags/p/">p</a>&gt;|&lt;<a title="&lt;restore&gt;" href="/index.php/the-tags/restore/">restore</a>&gt;|&lt;<a title="&lt;seg&gt;" href="/index.php/the-tags/seg/">seg</a>&gt;|&lt;<a title="&lt;sic&gt;" href="/index.php/the-tags/sic/">sic</a>&gt;|&lt;<a title="&lt;speaker&gt;" href="/index.php/the-tags/speaker/">speaker</a>&gt;|&lt;<a title="&lt;stage&gt;" href="/index.php/the-tags/stage/">stage</a>&gt;|&lt;<a title="&lt;stamp&gt;" href="/index.php/the-tags/stamp/">stamp</a>&gt;|&lt;<a title="&lt;unclear&gt;" href="/index.php/the-tags/unclear/">unclear</a>&gt;</p>
<p style="text-align: justify;">May contain:,&lt;<a title="&lt;anchor&gt;" href="/index.php/the-tags/anchor/">anchor</a>/&gt;|&lt;<a title="&lt;delSpan/&gt;" href="/index.php/the-tags/delspan/">delSpan</a>/&gt;|&lt;figDesc&gt;|&lt;<a title="&lt;floatingText&gt;" href="/index.php/the-tags/encoding-text/floatingtext/">floatingText</a>&gt;|&lt;<a title="&lt;lb/&gt;" href="/index.php/the-tags/lb/">lb</a>/&gt;|&lt;<a title="&lt;lg&gt;" href="/index.php/the-tags/lg/">lg</a>&gt;|&lt;<a title="&lt;metamark&gt;" href="/index.php/the-tags/metamark/">metamark</a>&gt;|&lt;<a title="&lt;note&gt;" href="/index.php/the-tags/note/">note</a>&gt;|&lt;<a title="&lt;pb/&gt;" href="/index.php/the-tags/pb/">pb</a>/&gt;
Attributes:,<span style="color: #2ea2cc;">@<strong>corresp</strong></span>|<span style="color: #2ea2cc;">@<strong>xml:id</strong></span>|<span style="color: #2ea2cc;">@<strong>n</strong></span>|<span style="color: #2ea2cc;">@<strong>type</strong></span>
[/table]</p>


<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">Doodles are drawings by the author during the writing process. We give every doodle a name, and a description. The description is surrounded by <code>&lt;figDesc&gt;</code> tags (which stands for 'figure description'), an the <code>&lt;figDesc&gt;</code> tags are in turn surrounded by <code>&lt;figure&gt;</code> tags.</p>
<p style="text-align: justify;"><a href="/wp-content/uploads/2014/09/doodle1.png"><img class="aligncenter wp-image-1350 size-thumbnail" src="/wp-content/uploads/2014/09/doodle1-150x150.png" alt="" width="150" height="150" /></a></p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]</p>
[ebs-panel-content]

[xml]&lt;figure type=&quot;doodle&quot; corresp=&quot;#06v&quot; xml:id=&quot;MS-HRC-SB-5-9-2__06v_-_doodle1&quot; n=&quot;104&quot;&gt;
	&lt;figDesc&gt;
		A simple stick figure, drawn in blue ink.
	&lt;/figDesc&gt;
&lt;/figure&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<hr />

<h3 style="text-align: justify;">Attributes</h3>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]</p>
<p style="text-align: justify;">[ebs-tab title="@xml:id" active="active"]</p>
<p style="text-align: justify;">The <code>@xml:id</code> attribute holds a unique identifier for the doodle. We like to encode the MS number, the page number and the fact that it's a doodle within this <code>@xml:id</code>.</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"][ebs-panel-header]For example:[/ebs-panel-header]</p>
[ebs-panel-content]

[xml]

&lt;figure xml:id=&quot;MS-HRC-SB-5-9-2__06v_-_doodle1&quot;&gt;

[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">[/ebs-tab]</p>
<p style="text-align: justify;">[ebs-tab title="@corresp"]</p>
<p style="text-align: justify;">The <code>@corresp</code> attribute holds a hashtag plus the page number of the location of the doodle.</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>


[xml]&lt;figure corresp=&quot;#06v&quot;&gt;[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">[/ebs-tab]</p>
<p style="text-align: justify;">[ebs-tab title="@n"]</p>
<p style="text-align: justify;">The <code>@n</code> attribute indicates the doodle's number. Please number all doodles, and start from 1 for each version of the text. If one version of the text is spread over more than one notebook, please do not start renumbering from one when you reach the second notebook, or the third.</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]
=&gt; Eng MS 1 (three nb's) &gt; contains 700 doodles
=&gt; Eng MS 2 (two nb's) &gt; contains 567 doodles
=&gt; Eng TS 1 (140 loose leaves) &gt; contains 60 doodles
[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">[/ebs-tab]</p>
<p style="text-align: justify;">[ebs-tab title="@type"]</p>
<p style="text-align: justify;">The <code>@type</code> attribute requires the value "doodle".</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]</p>


[xml]&lt;figure type=&quot;doodle&quot;&gt;[/xml]

[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: justify;">[/ebs-tab]</p>
<p style="text-align: justify;">[/ebs-tabs]</p>


<hr />
<p style="text-align: justify;">[ebs-panel style="panel-danger"]
[ebs-panel-header]
Important![/ebs-panel-header]
[ebs-panel-content]
The <code>@xml:id</code> also serves as a filename for an image of that doodle. Please crop every doodle (on the <code>"big.jpg"</code> facsimile in your images folder, not on the regular image), save it as the value of the <code>@xml:id</code> for that doodle + <code>.jpg</code>. For example:</p>


[xml]MS-HRC-SB-5-9-2__06v_-_doodlekjdn.jpg[/xml]

<p style="text-align: justify;">Then save the image in a "doodles" folder within the images folder. For example:</p>
<p style="text-align: justify;"><code>innommable/images/MS-HRC-SB-5-9-2/doodles/MS-HRC-SB-5-9-2__06v_-_doodle1.jpg</code></p>
<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>