---
id: 1278
title: 'Known Issues'
date: '2014-09-11T14:15:28+00:00'
author: Wout
excerpt: ''
layout: page
guid: 'http://uahost.uantwerpen.be/bdmp/?page_id=1278'
---

This page lists a number of problems that occur in the <a title="The Tags" href="/index.php/the-tags/">Encoding Manual</a> or the <a title="Forum" href="/?post_type=forum">Forum</a>, that we know the existence of, and are trying to solve in the future. If you find a problem that is not listed in this list, <a title="Contact" href="/index.php/more-info/contact/">please file a bug report trough our Contact Form</a>.
<h3>Encoding Manual</h3>
<h5>Syntax Highlighter Bug</h5>
The Syntax Highlighter (a WordPress plugin we use to display longer strings of code) seems to have a problem with the <code>&lt;l&gt;</code> element, and chooses to display the opening angled bracket of its opening and closing tags as the entity <code>&amp;lt;</code> rather than as <code>&lt;</code>. We do not yet know how to fix this bug. At the moment, it only appears <a title="The Text" href="/index.php/the-tags/encoding-text/">on this page</a>, under the 'Poetry' tab.
<h3>Forum</h3>
<h5>Edit Button</h5>
At this time, it is not yet possible to edit posts that have already been submitted. The 'Edit' button that will appear at the top right corner of your post will direct you to a page that 'has not been found'.
<h5>characters</h5>
In the Forum, not all characters will be displayed properly. Instead, unrecognized characters will be displayed as a black rhombus with a question mark in the middle. The list of characters that we know the forum does not (yet) support is:
<ul>
	<li>à</li>
</ul>
At the moment, it might be better to circumvent this error, for example by writing the letter without the accent (be it accompanied by some symbol to indicate the accent, or not).