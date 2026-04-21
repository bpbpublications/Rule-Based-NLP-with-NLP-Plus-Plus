
# Suggested Element Modifiers
Element modifiers for the suggested element are listed in the table below. The element modifier must be enclosed in square brackets<span style="font-weight: bold;"> [ ] </span>and placed<span style="font-weight: bold;">after</span> the element. The element modifier<span style="font-weight: bold;">layers</span> has several synonyms,<span style="font-weight: bold;">layer</span>,<span style="font-weight: bold;">attrs</span> and<span style="font-weight: bold;">attr</span>.



| <span style="font-weight: bold;">KEY</span>| **VALUE TYPE**| **DESCRIPTION**|
| --- | --- | --- |
| <a name=base>base| NONE| The suggested node is the bottom-most node to search when looking down a *singlet chain* for a match.  See also thesinglet modifier. |
| <a name=unsealed>unsealed| NONE| The suggested node will be searched for select nodes (i.e., nodes specified after @NODES marker).|
| <a name=layer>layers
layer
attrs
attr| LIST| After normal reduce,  perform additional reduces,  naming the nodes as in the list.  This enables layering of attributes in the parse tree. |



## See Also
[Phrase Element Modifiers](Phrase_element_modifiers.md),
[Rule Syntax](Rule_syntax.md)



Original HTML help file: [Suggested_element_modifiers](https://visualtext.org/help/Suggested_element_modifiers.htm)
