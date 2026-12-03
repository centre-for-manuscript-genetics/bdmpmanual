---
id: 1415
title: '4. Validation'
date: '2015-10-02T15:55:33+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/?page_id=1415'
---

<p style="text-align: justify;">As we explained in the<a title="Elements and Tags" href="/index.php/general-remarks/elements-and-tags/#Validation"> Elements and Tags</a> page of our <a title="General Remarks" href="/index.php/general-remarks/">General Remarks</a> section, it is not enough for your XML to be <strong>well-formed</strong>, it also has to be <strong>valid</strong>. This means that it has to conform to a specific <strong>validation schema</strong>. The all-encompassing schema that the TEI has developed for this purpose is tei_all. But, as we explained in <a title="First Things First: Markup" href="/index.php/general-remarks/markup/#Standards">First Things First: Markup</a>, we don't use all the TEI's tags at the BDMP. This makes the tei_all schema too heavy and self-contradictory for our purposes. To solve this problem, Lou Burnard encourages encoders to develop more limited, project-specific customizations of the TEI schema in his recent monograph <em><a title="What is the TEI" href="http://books.openedition.org/oep/426">What is the Text Encoding Initiative</a>. </em>In addition, such custom schemata can be used to indicate where the project deviates from the TEI, and to provide useful encoding suggestions in XML editors with on-the-fly validation like <a title="oXygen XML Editor" href="http://www.oxygenxml.com/">oXygen</a>.</p>
<p style="text-align: justify;">At the BDMP, we developed our custom schema through <a title="Roma" href="http://www.tei-c.org/Roma/">Roma</a>. This generates an ODD ('One Document Does it all') document in XML that includes all the necessary validation information, as well as a detailed description of all the (TEI-compliant) tags that are used. Because we use RelaxNG schemata to validate our XML, we used <a title="OxGarage" href="http://www.tei-c.org/oxgarage/#">OxGarage</a> to transform that 'ODD document' into a 'RelaxNG compact schema'. Both files can be downloaded by clicking on the button below. If you want, you can use the ODD file to generate different outputs through OxGarage yourself.</p>
<p style="text-align: justify;">Please note, however, that we use this schema for <strong>validation purposes only</strong>. For a more detailed and nuanced explanation of which tags we use where, and why, please refer to the Encoding Manual itself - and especially its section on <a title="The Tags" href="/index.php/the-tags/">The Tags</a>.</p>
[ebs-panel style="panel-danger"]
[ebs-panel-header]
Note:

[/ebs-panel-header]
[ebs-panel-content]
<p style="text-align: justify;">One of the places where the BDMP's schema deviates from the TEI, is that it allows plain text to be written in side <code>&lt;space&gt;</code> elements. If you want to know why we felt this deviation was necessary, please refer to <a title="Hiatus in MS." href="http://www.revistas.fflch.usp.br/manuscritica/article/view/2423/2134">'"(Hiatus in MS.) Towards a TEI Compliant Typology of Textual Lacunae in Samuel Beckett's Works'</a>.</p>
[/ebs-panel-content]
[/ebs-panel]
<p style="text-align: center;">[ebs-button style="btn-success btn-lg" icon="glyphicon glyphicon-download-alt" align="left" type="link" target="false" title="Download Schema" link="/wp-content/uploads/2016/11/BDMP-Schema-v9.zip"]</p>
<p style="text-align: center;"><span style="color: #999999;"><small><i>Schema version number: 9.0. Last updated on 18 November 2016.</i></small></span></p>