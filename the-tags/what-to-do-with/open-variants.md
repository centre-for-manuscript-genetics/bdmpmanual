---
id: 1028
title: 'Open Variants'
date: '2014-09-06T10:21:10+00:00'
author: 'Vincent Neyt'
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/?page_id=1028'
---

In case of an open variant or alternative reading, the inline variant is encoded as a <code>&lt;seg&gt;</code> with a <code>@type</code> attribute <code>"alternative"</code>. The other variant is encoded as an addition with a <code>@type</code> attribute. Both the <code>&lt;seg type="alternative"&gt;</code> and the <code>&lt;add type="alternative"&gt;</code> need an <code>xml:id</code>.

[ebs-panel style="panel-info"][ebs-panel-header]For example:[/ebs-panel-header]
[ebs-panel-content]
<a href="/wp-content/uploads/2014/09/open.png"><img class="aligncenter wp-image-1355 size-full" src="/wp-content/uploads/2014/09/open.png" alt="" width="791" height="115" /></a>

[xml]That is &lt;seg type=&quot;alternative&quot; xml:id=&quot;alt1&quot;&gt;an easy thing to say&lt;/seg&gt;
&lt;add place=&quot;supralinear&quot; xml:id=&quot;alt2&quot; type=&quot;alternative&quot;&gt;soon said&lt;/add&gt;.
[/xml]

[/ebs-panel-content]
[/ebs-panel]