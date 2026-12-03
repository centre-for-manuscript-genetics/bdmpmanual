---
id: 177
title: Spacing
date: '2014-04-24T08:14:02+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=177'
---

<h3 style="text-align: justify;">Mind the Gap!</h3>
<p style="text-align: justify;">Please use tags and spaces in such a way that, if you take out all the tags, you end up with a normally spaced text. Please do not put a space between the opening element of a tag and the first word within that tag, and also please do not put a space between the last word within a tag and the closing element. For example:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]

[xml]
A &lt;del&gt;deleted&lt;del&gt; word = CORRECT
A &lt;del&gt; deleted &lt;del&gt; word = INCORRECT
A&lt;del&gt; deleted &lt;del&gt;word = INCORRECT
[/xml]

[/ebs-panel-content]
[/ebs-panel]

<hr />

[ebs-panel style="panel-danger"]
[ebs-panel-header]Important![/ebs-panel-header]
[ebs-panel-content]
<p style="text-align: justify;">For everything to work correctly, the <a title="&lt;seg&gt;" href="/index.php/seg/"><code>&lt;seg&gt;</code></a> and <a title="&lt;lb/&gt;" href="/index.php/lb/"><code>&lt;lb/&gt;</code></a> tags each have to meet some very specific spacing requirements. For more information, please refer to their more detailed individual descriptions.</p>
[/ebs-panel-content]
[/ebs-panel]