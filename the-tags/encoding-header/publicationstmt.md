---
id: 866
title: '&lt;publicationStmt&gt;'
date: '2014-08-11T11:40:28+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=866'
---

<h3 style="text-align: justify;">Validation Information:</h3>
[table border="1" colwidth="115"]
Rules,Values
Contained by:,&lt;<a title="&lt;fileDesc&gt;" href="/index.php/the-tags/encoding-header/filedesc/">fileDesc</a>&gt;
May contain:,&lt;<a title="&lt;authority&gt;" href="/index.php/the-tags/encoding-header/publicationStmt/#authority">authority</a>&gt;|&lt;<a title="&lt;availability&gt;" href="/index.php/the-tags/encoding-header/publicationstmt/#availability">availability</a>&gt;|&lt;<a title="&lt;pubPlace&gt;" href="/index.php/the-tags/encoding-header/publicationStmt/#pubplace">pubPlace</a>&gt;|
Attributes:, none<span style="color: #2ea2cc;"><b> </b></span>[/table]

<hr />

<h3 style="text-align: justify;">What is it?</h3>
<p style="text-align: justify;">The <code>&lt;publicationStmt&gt;</code> element contains information about the electronic file's publication and distribution. It is subdivided into three small sub-elements: <code>&lt;authority&gt;</code>, <code>&lt;pubPlace&gt;</code>, and <code>&lt;availability&gt;</code>.</p>


<hr />

<h3 style="text-align: justify;">Sub-elements:</h3>
<a name="authority"></a>
<h5>&lt;authority&gt;</h5>
The <code>&lt;authority&gt;</code> element contains the person or agency responsible for making the work available. In our case, this is the <a title="CMG" href="https://www.uantwerpen.be/en/rg/centre-for-manuscript-genetics/">Centre for Manuscript Genetics</a> at the <a title="UAntwerp" href="https://www.uantwerpen.be/">University of Antwerp</a>:

[ebs-panel style="panel-info"]

[ebs-panel-content]

[xml]&lt;authority&gt;Centre for Manuscript Genetics (University of Antwerp)&lt;/authority&gt;[/xml]

[/ebs-panel-content]
[/ebs-panel]

<a name="pubPlace"></a>
<h5>&lt;pubPlace&gt;</h5>
<p style="text-align: justify;">The <code>&lt;pubPlace&gt;</code> element contains the place of publication, in our case Antwerp:</p>
[ebs-panel style="panel-info"]
[ebs-panel-content]
&lt;pubPlace&gt;Antwerp&lt;/pubPlace&gt;
[/ebs-panel-content]
[/ebs-panel]

<a name="availability"></a>
<h5>&lt;availability&gt;</h5>
<p style="text-align: justify;">The <code>&lt;availability&gt;</code> element contains information regarding the copyright status of the electronic document. Due to copyright reasons, our <code>&lt;availability&gt;</code> statement says 'Not to be distributed outside the project':</p>
[ebs-panel style="panel-info"]

[ebs-panel-content]

[xml]&lt;availability&gt;Not to be distributed outside the project&lt;/availability&gt;[/xml]

[/ebs-panel-content]
[/ebs-panel]