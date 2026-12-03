---
id: 76
title: '2. The Text'
date: '2014-04-23T14:22:05+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=76'
---

<p style="text-align: justify;">As the second child of our project's <code>&lt;TEI&gt;</code> element, the <code>&lt;text&gt;</code> element contains the encoded transcription of all of the text on the documents. At the <a title="BDMP" href="http://www.beckettarchive.org">Beckett Digital Manuscript Project</a>, we work with three different types of text: prose, poetry, and drama. You can find a minimally encoded example of each of these types of text below, and more information on all of the tags we use in the <code>&lt;text&gt;</code> element in the tree-like tag structure in the sidebar on the right.</p>
[ebs-tabs class="yourcustomclass"]
[ebs-tab title="Prose" active="active"]

[ebs-panel style="panel-info"]
[ebs-panel-header]Prose Example[/ebs-panel-header]
[ebs-panel-content]

[xml]
&lt;text xml:id=&quot;MS-UoR-2934&quot;&gt;
	&lt;body&gt;
&lt;div type=&quot;page&quot; n=&quot;01r&quot; rend=&quot;recto&quot;&gt;
		&lt;pb n=&quot;01r&quot;/&gt;
		&lt;head&gt;TITLE&lt;/head&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0127]&quot;&gt;xxx.&lt;/seg&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0127|001]&quot; rend=&quot;part1&quot;&gt;xxxxx xxx xxx xxxxxxxxxxxxxxxxx &lt;/seg&gt;

&lt;/div&gt;
&lt;div type=&quot;page&quot; n=&quot;02r&quot; rend=&quot;recto&quot;&gt;
		&lt;pb n=&quot;02r&quot;/&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0127|001]&quot; rend=&quot;part2&quot;&gt;xxxxxxxxx.&lt;/seg&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0128]&quot;&gt;xxxxxxxxxx.&lt;/seg&gt;

&lt;seg n=&quot;MS-UoR-2934,[0129]&quot;&gt;xxxx.&lt;/seg&gt;
			&lt;seg type=&quot;paralipomena&quot;&gt;xxx.&lt;/seg&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0130]&quot;&gt;xxxxxx.&lt;/seg&gt;
			&lt;seg n=&quot;MS-UoR-2934,[0130]&quot;&gt;xxxxxxxxxxxxxx xxxxxxxx.&lt;/seg&gt;&lt;/div&gt;
&lt;/body&gt;
&lt;/text&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
<h5></h5>
[/ebs-tab]
[ebs-tab title="Poetry"]
[ebs-panel style="panel-info"]
[ebs-panel-header]Prose Example[/ebs-panel-header]
[ebs-panel-content]

[xml]
&lt;text xml:id=&quot;MS-UoR-3316&quot;&gt;
	&lt;body&gt;
		&lt;div type=&quot;poem&quot; n=&quot;01&quot;&gt;
		&lt;head&gt;Comment dire&lt;/head&gt;
			&lt;lg&gt;
			&lt;l n=&quot;MS-UoR-3316,[0001]&quot;&gt;xxx&lt;/l&gt;
			&lt;l n=&quot;MS-UoR-3316,[0002]&quot;&gt;xxx&lt;/l&gt;
			&lt;l n=&quot;MS-UoR-3316,[0003]&quot;&gt;xxx&lt;/l&gt;
			&lt;/lg&gt;
		&lt;/div&gt;
	&lt;/body&gt;
&lt;/text&gt;
[/xml]

<p style="text-align: justify;">[/ebs-panel-content][ebs-panel-footer]<strong>WARNING:</strong> due to a bug in the Wordpress software, the <code>&lt;l&gt;</code> element is not visualized properly, as its opening angled brackets (of the opening and closing tags) are replaced by its <a title="Entities" href="/index.php/general-remarks/entries/">entity</a> <code>&amp;lt;</code>. We are sorry we cannot fix this at problem the moment. [/ebs-panel-footer]
[/ebs-panel]
[/ebs-tab]</p>
[ebs-tab title="Drama"]

[ebs-panel style="panel-info"]
[ebs-panel-header]Drama Example[/ebs-panel-header]
[ebs-panel-content]

[xml]
&lt;text xml:id=&quot;MS-HRC-2352&quot;&gt;
	&lt;body&gt;
	  &lt;div type=&quot;act&quot; n=&quot;01&quot;&gt;
		&lt;head&gt;Act I&lt;head&gt;
		&lt;seg n=&quot;MS-HRC-2352,[0001]&quot;&gt;&lt;stage&gt;Enter Clov.&lt;/stage&gt;&lt;/seg&gt;
		&lt;sp who=&quot;c&quot;&gt;&lt;speaker&gt;Clov&lt;/speaker&gt;
				&lt;seg n=&quot;MS-HRC-2352,[0002]&quot;&gt;xxx&lt;/seg&gt;
				&lt;seg n=&quot;MS-HRC-2352,[0003]&quot;&gt;xxx&lt;/seg&gt;

		&lt;/sp&gt;
		&lt;sp who=&quot;h&quot;&gt;&lt;speaker&gt;Hamm&lt;/speaker&gt;
				&lt;seg n=&quot;MS-HRC-2352,[0004]&quot;&gt;xxx&lt;/seg&gt;

		&lt;/sp&gt;
	  &lt;/div&gt;
	&lt;/body&gt;
&lt;/text&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]
[/ebs-tab]
[/ebs-tabs]