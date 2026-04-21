
# down

## Purpose
Fetch first child of given concept. 


## Syntax
```
returnedConcept = down(currentConcept)

returnedConcept - type: con
currentConcept - type: con

```

## Returns
First child concept. 


## Remarks
If currentConcept is a bad concept,  a warning is written to output log.  If there is no child of currentConcept,  a warning is written to the output log. 


## Example
<img src="Image%20Files/naveg. gif" style="width: 196px; height: 216px; border-style: none; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=196 height=216 border=0>

Run the following code using the KB shown above:

```
@CODE
# Find 'mother' in the KB
G("First") = findhierconcept("mother",  findroot());
# goto parent concept (female)
G("Second") = up(G("First"));
"output. txt"<< conceptname(G("Second"))<< "\n";
# go back down to 'mother'
G("First") = down(G("Second"));
"output. txt"<< conceptname(G("First"))<< "\n";
# find mother's first sibling,  which should be 'daughter'
G("Second") = next(G("First"));
"output. txt"<< conceptname(G("Second"))<< "\n";
# find daughter's previous sibling,  which should be mother
G("First") = prev(G("Second"));
"output. txt"<< conceptname(G("First"))<< "\n";

```
The output should look like:

```
female
mother
daughter
mother

```

## See Also
[up](up.md), [prev](prev.md), [next](next.md), [Knowledge Base Functions](Table_of_Knowledge_Base_Functions.md)


Original HTML help file: [down](https://visualtext.org/help/down.htm)
