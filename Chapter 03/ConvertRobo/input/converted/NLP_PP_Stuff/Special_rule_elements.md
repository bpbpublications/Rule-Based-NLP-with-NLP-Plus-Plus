
# Special Rule Elements
NLP++ has a set of predefined rule elements that make writing rules easier. These **special rule elements** match various types of tokens such as alpha characters,  punctuation,  wildcards,  etc. For examples of these special rule elements,  refer to the individual pages included in the Special Rule Elements section. 

Special rule elements are given in the following table. 



| <span style="font-weight: bold;">RULE ELEMENT</span>| <span style="font-weight: bold;">DESCRIPTION</span>|
| --- | --- |
| <a NAME=xWILD>_xWILD| Match anything. _xWILD is an unrestricted wildcard.  Key-value pairs may add restrictions on number of nodes matched and on what is matched.  (Note: with a *match* or *fail* list,  _xWILD becomes an "OR" matching function. )|
| <a name=xANY>_xANY| Match any single node.  (WARNING:A rule written with _xANY [max=0] will not work. _xANY is not implemented as a wildcard. Instead,  the near equivalent _xANY _xWILD should be used. )|
| <a name=xNIL>_xNIL| Match nothing. _xNIL designates a suggested element when the rule performs a special action,  such as removing the matched nodes from the parse tree.  (_xNIL has no special action,  but serves as documentation for the rule writer. )|
| <a NAME=xALPHA>_xALPHA| Match an alphabetic token,  including accented and other extended ANSI chars. |
| <a name=xCTRL>_xCTRL| Match control and nonalphabetic extended ANSI characters.  (See _xALPHA. )|
| <a NAME=xNUM>_xNUM| Match a numeric token. |
| <a name=xPUNCT>_xPUNCT| Match a punctuation token. |
| <a NAME=xWHITE>_xWHITE| Match a whitespace token,  *including* newline. |
| <a name=xBLANK>_xBLANK| Match a whitespace token,  *excluding* newline.  Equivalent to ***xWILD [match=(\ \t)]***|
| <a name=xCAP>_xCAP| Match an alphabetic with uppercase first letter. |
| _xCAPLET| Match an alphabetic consisting of a single capitalized letter.  **NEW**|
| _xLET| Match an alphabetic consisting of a single letter.  **NEW**|
| <a name=xEOF>_xEOF| Match the end of file. |
| <a NAME=xSTART>_xSTART| Match if at the start of a phrase (or "segment"). |
| <a name=xEND>_xEND| Match if at the end of a phrase (or "segment"). |



## See Also
[Phrase Element Modifiers](Phrase_element_modifiers.md)[<br> Suggested Element Modifiers](Suggested_element_modifiers.md),
[Rule Syntax](Rule_syntax.md)



Original HTML help file: [Special_rule_elements](https://visualtext.org/help/Special_rule_elements.htm)
