---
id: 73
title: '1. The Header'
date: '2014-04-23T14:20:22+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/EncodingManual/?page_id=73'
---

<p style="text-align: justify;">As the first direct child of any <code>&lt;TEI&gt;</code> element, the <code>&lt;teiHeader&gt;</code> contains all of the file's meta-information: the document's name, information about the transcribers, general information about the <a title="BDMP" href="http://www.beckettarchive.org">Beckett Digital Manuscript Project</a>, etc.  Because it is a somewhat generic part of the XML file, it is usually the last thing we update. While you are encoding, you therefore generally don't need to bother filling all this information in. Instead, you can just copy/paste the <code>&lt;teiHeader&gt;</code> in the example below, and we'll adjust and update it afterwards.</p>
<p style="text-align: justify;">Still, the <code>&lt;teiHeader&gt;</code> is in itself of course also an important (and obligatory!) part of TEI encoding, and so you might be interested in the tags we use there, and what their content could or should be. And in a few exceptional cases, more advanced encoders might want to fill in some information in the <code>&lt;teiHeader&gt;</code> to check if a specific feature is visualized correctly (<a title="&lt;seg&gt;" href="/index.php/the-tags/encoding-text/seg/#pane-0-2">see, for instance, the type="transposition" attribute of the &lt;seg&gt; tag</a>). For those purposes, we have this section on the header to the <a title="Home" href="/index.php/">Encoding Manual</a>. Rather than give you a complete list of all the tags that are used in this part of the encoding, we have decided to divide this section of the manual up into the three modules we use: <code>&lt;fileDesc&gt;</code>, <code>&lt;encodingDesc&gt;</code>, and <code>&lt;profileDesc&gt;</code>. The first of these three, <code>&lt;fileDesc&gt;</code> has in turn been subdivided into three submodules: <code>&lt;titleStmt&gt;</code>, <code>&lt;publicationStmt&gt;</code>, and <code>&lt;sourceDesc&gt;</code>. You will find a link to each of these (sub)modules in the tree-like tag structure in the sidebar on the right; and an example of a complete <code>&lt;teiHeader&gt;</code> below.</p>


<hr />
<p style="text-align: justify;">[ebs-tabs]</p>
<p style="text-align: justify;">[ebs-tab title="Example" active="active"]</p>
[ebs-panel style="panel-info"]
[ebs-panel-header]
Example &lt;teiHeader&gt;
[/ebs-panel-header]
[ebs-panel-content]

[xml]
&lt;teiHeader type=&quot;text&quot;&gt;
&lt;fileDesc&gt;
	&lt;titleStmt&gt;
		&lt;title xml:id=&quot;UNN&quot;&gt;The Unnamable&lt;/title&gt;
 		&lt;author xml:id=&quot;SB&quot;&gt;&lt;name&gt;Samuel Beckett&lt;/name&gt;&lt;/author&gt;
 		&lt;principal&gt;&lt;name xml:id=&quot;SW&quot;&gt;Shane Weller&lt;/name&gt; &amp;amp; &lt;name xml:id=&quot;DVH&quot;&gt;Dirk Van Hulle&lt;/name&gt;&lt;/principal&gt;
 		&lt;principal&gt;&lt;name xml:id=&quot;VN&quot;&gt;Vincent Neyt&lt;/name&gt;&lt;/principal&gt;
 		&lt;principal&gt;&lt;name xml:id=&quot;WD&quot;&gt;Wout Dillen&lt;/name&gt;&lt;/principal&gt;
 		&lt;funder&gt;
 			&lt;name&gt;Centre for Manuscript Genetics (UA)&lt;/name&gt;
 			&lt;address&gt;
 				&lt;addrLine&gt;Universiteit Antwerpen (UA)&lt;/addrLine&gt;
				&lt;addrLine&gt;Prinsstraat 13&lt;/addrLine&gt;
 				&lt;addrLine&gt;B-2000 Antwerpen&lt;/addrLine&gt;
 				&lt;addrLine&gt;Belgium&lt;/addrLine&gt;
 				&lt;addrLine&gt;tel: +32 (0)3 220 42 46&lt;/addrLine&gt;
 				&lt;addrLine&gt;email: dirk.vanhulle@ua.ac.be&lt;/addrLine&gt;
 			&lt;/address&gt;
 		&lt;/funder&gt;
 		&lt;respStmt&gt;
			&lt;name&gt;Dirk Van Hulle&lt;/name&gt;
 			&lt;resp&gt;SBDMP coordinator, encoding scheme, TEI customization&lt;/resp&gt;
 		&lt;/respStmt&gt;
 		&lt;respStmt&gt;
			&lt;name&gt;Vincent Neyt&lt;/name&gt;
 			&lt;resp&gt;Project architecture, encoding scheme, TEI customization&lt;/resp&gt;
		&lt;/respStmt&gt;
 	&lt;/titleStmt&gt;
 	&lt;extent/&gt;
 &lt;publicationStmt&gt;
 	&lt;authority&gt;Centre for Manuscript Genetics (University of Antwerp)&lt;/authority&gt;
 	&lt;pubPlace&gt;Antwerp&lt;/pubPlace&gt;
 	&lt;availability&gt;
 		&lt;p&gt;Not to be distributed outside the project&lt;/p&gt;
 	&lt;/availability&gt;
 &lt;/publicationStmt&gt;
 &lt;sourceDesc&gt;
 	&lt;bibl&gt;abbreviated in the Manuscript Chronology as EN1&lt;lb/&gt;&lt;lb/&gt;
 	&quot;Written in blue and red inks in three notebooks. Each notebook has, in Beckett's hand, the title, number of the notebook, and the note, 'original manuscript of the author's translation'. The second notebook has the additional phrase (title?) 'Beyond words?' The last manuscript page of the third notebook bears the inscription: 'This is the original MS of my translation of L'Innommable / For my friend Jake Schwartz, / with my best wishes. / Samuel Beckett / March 1958.'&quot;&lt;lb/&gt;&lt;lb/&gt;
 	Lake, Carlton, ed. (1984), &lt;hi rend=&quot;i&quot;&gt;No Symbols Where None Intended: A Catalogue of Books, Manuscripts and Other Material Relating to Samuel Beckett in the Collections of the Humanities Research Center&lt;/hi&gt; (Austin: Humanities Research Center), p. 62, item 112&lt;/bibl&gt;
 &lt;/sourceDesc&gt;
 &lt;/fileDesc&gt;
 &lt;encodingDesc&gt;
 	&lt;tagsDecl&gt;
		&lt;rendition xml:id=&quot;blueblackink&quot;&gt;#153E7E&lt;/rendition&gt;
		&lt;rendition xml:id=&quot;redink&quot;&gt;#B00000&lt;/rendition&gt;
		&lt;rendition xml:id=&quot;pencil&quot;&gt;#666666&lt;/rendition&gt;
	&lt;/tagsDecl&gt;
 	&lt;editorialDecl&gt;
 		&lt;p&gt;&lt;list&gt;
 			&lt;item&gt;Correction:&lt;/item&gt;
 			&lt;item&gt;Normalization:&lt;/item&gt;
 			&lt;item&gt;Quotation:&lt;/item&gt;
			&lt;item&gt;Hyphenation:&lt;/item&gt;
			&lt;item&gt;Interpretation:&lt;/item&gt;
 		&lt;/list&gt;&lt;/p&gt;
	 &lt;/editorialDecl&gt;
 &lt;/encodingDesc&gt;
 &lt;profileDesc&gt;
	&lt;handNotes&gt;
		&lt;handNote scope=&quot;major&quot; medium=&quot;blueblack_ink&quot;/&gt;
		&lt;handNote medium=&quot;red_ink&quot;/&gt;
		&lt;handNote medium=&quot;pencil&quot;/&gt;
	&lt;/handNotes&gt;
	&lt;langUsage&gt;
		&lt;language ident=&quot;FR&quot;/&gt;
		&lt;language ident=&quot;EN&quot;/&gt;
	&lt;/langUsage&gt;
	&lt;listTranspose&gt;
 		&lt;transpose&gt;
 		&lt;ptr target=&quot;#transpo2&quot;/&gt;
 		&lt;ptr target=&quot;#transpo1&quot;/&gt;
 		&lt;/transpose&gt;
	&lt;/listTranspose&gt;
&lt;/profileDesc&gt;
&lt;/teiHeader&gt;
[/xml]

[/ebs-panel-content]
[/ebs-panel]

[/ebs-tab]

[/ebs-tabs]