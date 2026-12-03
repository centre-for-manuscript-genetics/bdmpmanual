---
id: 852
title: 'How to Read the Manual'
date: '2014-08-11T09:51:34+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=852'
---

<h3 style="text-align: justify;">General Remarks</h3>
<p style="text-align: justify;">If this is the first time you are visiting this website (or even reading our Encoding Manual in general), it might be a good idea to start off by reading our <a title="General Remarks" href="/index.php/general-remarks/">General Remarks</a> pages. The first three of those (<a style="color: #da4453;" title="Markup" href="/index.php/general-remarks/markup/">First Things First: Markup</a>, <a style="color: #da4453;" title="Elements &amp; Tags" href="/index.php/general-remarks/elements-and-tags/">Elements and Tags</a>, and<span style="color: #000000;"> </span><a style="color: #da4453;" title="Attributes &amp; Values" href="/index.php/general-remarks/attributes-and-their-values/">Attributes and Their Values</a>) offer some very basic information on (TEI-)XML in general, while the last three (<a style="color: #da4453;" title="xml:id" href="/index.php/general-remarks/special-case-xmlid/">Special Case: @xml:id</a>, <a style="color: #da4453;" title="Entities" href="/index.php/general-remarks/entities/">Entities</a>, and <a style="color: #da4453;" title="Spacing" href="/index.php/general-remarks/spacing/">Spacing</a>) each discuss a specific feature of (our) encoding in more detail.</p>

<h3 style="text-align: justify;">Specific Tags</h3>
<p style="text-align: justify;">If you are interested in a specific element, you can try navigating your way to its description by entering its name in the search bar (in the sidebar on the righthand side of each page). Or, if you know whether it's an element that either belongs in <a title="1. The Header" href="/index.php/the-tags/encoding-header/">The Header</a> or in <a title="2. The Text" href="/index.php/the-tags/encoding-text/">The Text</a>, you can navigate your way to either one of those pages, and find their respective elements presented in a tree-like structure in the sidebar on your right, that tells you on which level you would be most likely to find that element. In <a title="2. The Text" href="/index.php/the-tags/encoding-text/">The Text</a> section, this tree-like structure displays all of the tags we use in the <code>&lt;text&gt;</code> element. <a title="1. The Header" href="/index.php/the-tags/encoding-header/">The Header</a> section works a little differently, as it is subdivided into the <code>&lt;teiHeader&gt;</code>'s three major modules (one of which is subdivided into three submodules). Each of these (sub)modules contains more detailed information on all of the tags that can be used within those modules.</p>

<h3 style="text-align: justify;">Code</h3>
<p style="text-align: justify;">As you may already have noticed in the above, when elements, attributes, entities, small snippets of code etc. are mentioned in the text, they are rendered in red with a grey background like this: <code>&lt;element&gt;</code> <code>@attribute</code> <code>#&amp;entity;</code>. We are currently in the process of linking the elements that are mentioned in the text to their individual tag descriptions, so you can click on them for an even faster navigation experience. When this process is finished, we will let you know through the <a title="News and Updates" href="/index.php/more-info/news-and-updates/">News and Updates</a> page.</p>
<p style="text-align: justify;">Larger strings of code are separated from the text itself (like you would a <code>&lt;blockquote&gt;</code>), put inside a blue panel, and rendered with syntax highlights. Although we try to make these strings of code as readable as possible by using hard returns and spacing to indicate element nesting, they may not fit inside the panel, depending on your screen size. In that case, you can always scroll the panel horizontally to read the rest of the code, as in the following example:</p>
<p style="text-align: justify;">[ebs-panel style="panel-info"]
[ebs-panel-content]</p>


[xml]

This is an example of a very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very very long string of code.

Scroll this panel horizontally to read all of the code.
[/xml]

<p style="text-align: justify;">[/ebs-panel-content]
[/ebs-panel]</p>

<h3 style="text-align: justify;">Validation information</h3>
<p style="text-align: justify;">Each tag description starts with a table that contains the element's validation information. This table should speak for itself: in the XML transcription of the text, the element <strong>has to be a direct child</strong> of one of the tags in the <strong>Contained by</strong> row, and <strong>can only have </strong>those<strong> </strong>elements<b> </b>in the <strong>May Contain</strong> row <strong>as its direct children</strong>. To find out why this is the case (and what are child or parent tags in the first place), please read the <a title="Elements and Tags" href="/index.php/general-remarks/elements-and-tags/#Validation">Validation</a> section of the <a title="Elements and Tags" href="/index.php/general-remarks/elements-and-tags/">Elements and Tags</a> page. The last row of the table contains the attributes the element may have, with obligatory attributes r<span style="color: #000000;">endered in </span><span style="color: #2ea2cc;"><span style="font-weight: bold;">blue</span></span><span style="color: #000000;">, and optional attributes rendered in </span><span style="font-weight: bold; color: #000000;">black</span><span style="color: #000000;">.</span></p>

<h3 style="text-align: justify;">Other information</h3>
<p style="text-align: justify;">The rest of the tag description gives you more information about the element itself. The first part, titled '<strong>What is it?</strong>' will give you a short description of what the element stands for, and how we use it. If the element in question has any attributes, they will be listed under the next heading, titled '<strong>Attributes</strong>'. This section is subdivided into different 'tabs',  each of which explains the use of one of the element's attributes, like this:</p>
<p style="text-align: justify;">[ebs-tabs class="yourcustomclass"]
[ebs-tab title="@attribute 1" active="active"]<em>A description of the element's first attribute. Click tabs above to navigate.</em>[/ebs-tab]
[ebs-tab title="@attribute 2"]<em>A description of the element's second attribute. <em>Click tabs above to navigate.</em></em>[/ebs-tab]
[ebs-tab title="@attribute 3"]<em>A description of the element's third attribute. <em>Click tabs above to navigate.</em></em>[/ebs-tab]
[ebs-tab title="@attribute 4"]<em>A description of the element's fourth attribute. <em>Click tabs above to navigate.</em></em>[/ebs-tab]
[/ebs-tabs]</p>
<p style="text-align: justify;">You can read the description of each of these attributes by clicking on the relevant tab. If there is anything else you need to know about the element you're researching, you will find it listed below the attribute description.</p>