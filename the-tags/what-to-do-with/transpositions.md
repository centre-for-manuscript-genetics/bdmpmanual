---
id: 1033
title: Transpositions
date: '2014-09-06T10:23:27+00:00'
author: 'Vincent Neyt'
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/?page_id=1033'
---

<p style="text-align: justify;">A transposition takes place when the author indicates that the order of two scraps of text have to switch places. In this case, each 'scrap' will need a <code>@type="transposition"</code> attribute, and a unique <code>@xml:id</code>.</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-header]
For example:
[/ebs-panel-header]
[ebs-panel-content]
<a href="/wp-content/uploads/2014/09/transp.png"><img class="aligncenter wp-image-1363 size-full" src="/wp-content/uploads/2014/09/transp.png" alt="" width="659" height="132" /></a></p>


[xml]
&lt;seg type=&quot;transposition&quot; xml:id=&quot;trans1&quot;&gt;It is&lt;/seg&gt;
&lt;seg type=&quot;transposition&quot; xml:id=&quot;trans2&quot;&gt;perhaps&lt;/seg&gt; something breaking,
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>
<p style="text-align: justify;">Don't be alarmed if the transposition is not immediately visualized: this visualization will only occur when we have declared the <code>@xml:id</code>s for transposition in the header.</p>
[ebs-panel style="panel-info"][ebs-panel-header]For example:[/ebs-panel-header]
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