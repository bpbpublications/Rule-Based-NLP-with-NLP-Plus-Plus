
# Phrase Element Modifiers
Element modifiers that can be used in a rule's phrase are listed in the table below.  The element modifier must be enclosed in square brackets** [ ] **and placed **after** the element.  Some element modifiers have synonyms. The modifier trigger,  for example can be written as **[trigger]**,  **[trig]**,  or **[t]**. 



| **KEY**| **VALUE TYPE**| **DESCRIPTION**|
| --- | --- | --- |
| deaccent,  deacc,  da| NONE| Match alphabetic,  ignoring presence or absence of accent marks on characters.  **NEW IN VERSION 2**. |
| **<a NAME=trigger>trigger,trig,****
 t**| NONE| Match the current element first.  E. g. , 
_*np- det quan adj noun ****[t]**** @@*|
| **<a NAME=min>min**| NUM| Specify the minimum number of nodes to match. 0 means the current element is optional.  E. g. ,  *boys- the [****min=0**** max=1] boys @@*|
| **<a NAME=max>max**| NUM| Specify the maximum number of nodes to match. 0 means the current element can match an indefinite number of nodes.  E. g. ,  *htmltag- \ xWILD [min=1 ****max=100****] \ @@*|
| **<a NAME=opt>opt,option,optional,****
 o**| NONE| Match a minimum of 0 and a maximum of 1 node.  (Short for min=0 max=1).  E. g. ,  *vgroup- modal [****opt****] have [****opt****] be [****opt****] verb @@*|
| **<a NAME=one>one**| NONE| Match exactly one node.  (Short for min=1 max=1). |
| **<a NAME=star>star**| NONE| Indefinite repetition.  Match a minimum of 0 up to any number of nodes.  (Short for min=0 max=0). |
| **<a NAME=plus>plus**| NONE| Indefinite repetition.  Match a minimum of 1 up to any number of nodes.  (Short for min=1 max=0). |
| **<a NAME=group>group, gp**| NAME| Gather nodes that matched the current element under a single node with NAME as its name.  Analogous to POST Action **group**. |
| **<a NAME=rename>rename,ren**| NAME| Rename every node that matched the current element to NAME.  E. g. ,  *locfield- location \: xWILD [****ren=location****] \n @@*|
| **<a NAME=singlet>singlet,****
 <a NAME=s>s**| NONE| Search a node's descendants for a match.  Stop looking down when a node has more than one child or has the BASE attribute set.  E. g. ,  *abbr- unk \. ****[s]**** @@*SeeBASE. |
| **<a NAME=tree>tree**| NONE| Search node's entire subtree for a match.  (Overuse of this may degrade analyzer performance. )|
| **<a NAME=match>matches,****
 match**| LIST| For _xWILD element only.  Match if element is in a match list.  Used as a restricted wildcard and succeeds only if one of the list names matches a node.  E. g. ,  *james- xWILD [****match=(jim jimmy james)**** singlet min=1 max=1] @@*|
| **<a NAME=fail>fails,****
 fail**| LIST| For *ANY* element.  Fail to match if node matches anything on the list.  E. g. ,  *par- xWILD [****fail=(endofpar par)**** min=1 max=0] @@*|
| **<a NAME=except>excepts, except**| LIST| For _xWILD only.  Matching an item on the except list negates the effect of a match on the *match* or fail *list*. Must be accompanied by a single *match* or *fail* list. |
| **<a NAME=lookahead>lookahead, look**| NONE| Designate the first lookahead element of a rule.  The first node matching the lookahead element or to the right of it will be the locus where the rule matcher *continues* matching.  WARNING: A reduce action such as *singler* or *noop* should be used to ensure that the lookahead node and nodes to its right are not included in the current rule reduction. |
| **<a NAME=layer>layers, layer,****
 attrs, attr**| LIST| Layer additional attributes for the element in the parse tree,  as "mini-reductions".  Use the names in the list to name nodes.  Note: each node that matched current rule element will be layered. (These modifiers can also be used as suggested element modifiers. )|
| **<a NAME=recurse>recurse, nest,****
 passes, pass**| LIST| Invoke a recursive rules pass on nodes that matched the current rule element.  E. g. ,  *tag- \ xWILD [****nest=(tagrules)****] \ @@. *(SeeRECURSE Region. )|


**WARNING**:
fails on the phrase **b b(subnode c**),  because the repeating _b element greedily gobbles up the second _b node.  The rule matcher will not back up to find that the rule can be made to work.  Unrestricted _xWILD is the **only** rule element that is "backup-aware". 

## &nbsp;<!--kadov_tag{{</spaces>}}-->See Also
[Special Rule Elements](Special_rule_elements.md)

[Suggested Element Modifiers](Suggested_element_modifiers.md)

[Rule Syntax&nbsp;](Rule_syntax.md)



Original HTML help file: [Phrase_element_modifiers](https://visualtext.org/help/Phrase_element_modifiers.htm)
