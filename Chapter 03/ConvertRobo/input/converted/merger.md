
# merger

## Purpose
Perform a single tier reduction that dissolves each top level node in the matched range. 


## Syntax
```
merger(number1,  number2)

number1 - type: int
number2 - type: int

```

## Returns

## Remarks

## Example
```
# Remove the two _adjs nodes
# from the parse tree,  merging
# their children under a new
# _adjs node. 
 @POST
 merger(1,2);
 @RULES
 adjs- adjs adjs xyz @@

```

## See Also
[merge](merge.md), [group](group.md), [excise](excise.md), [splice](splice.md), [POST Actions](NLP_PP_Stuff/AT-POST_Actions.md#table_of_@POST_Actions)







Original HTML help file: [merger](https://visualtext.org/help/merger.htm)
