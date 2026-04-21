
# getstrval

## Purpose
Fetch the string value from a KB value object. 


## Syntax
```
returnedString = getstrval(aValue);

returnedString - type: str
aValue - type: val

```

## Returns
A string,  *returnedString*,  representing the name of the input value,  *aValue*. 


## Remarks
Concepts can have zero or more attributes.  Each attribute can have zero or more values.  This function takes a value as argument and returns the string associated with *aValue*.  Writes an error message to the output log if *aValue* is a number,  rather than a string.  If passed a bad argument value,  the function writes an error message to the output log. 


## Example
To demonstrate getstrval,  we first need to build a KB:

```
@CODE
# if you find apples in the concept hierarchy
if (findconcept(findroot(), "apple"))
# kill them (to start fresh)
rmconcept(findconcept(findroot(), "apple"));
# Create the apple concept
G("apple") = makeconcept(findroot(), "apple");
# Apples have color
addstrval(G("apple"), "have", "color");
# Apple's color is red
addstrval(G("apple"), "color", "red");
# Apple's color is also green and yellow
addstrval(G("apple"), "color", "green and yellow");

```
The code creates a KB like this:

```
<img src="Image%20Files/apple. gif" style="width: 470px; height: 378px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=470 height=378 border=1>

```
The following code accesses the KB's attributes and values:

```
# Find apple's attribute list
G("attrList") = findattrs(G("apple"));
# Find the list of values of the first attribute
G("valList") = attrvals(G("attrList"));
# print out the first attribute's name and value
if(attrname(G("attrList"))){
"output. txt"<< "1) first attribute of apple is: "
<< attrname(G("attrList"))<< "\n";
"output. txt"<< "2) first value of that attribute is: "
<< getstrval(G("valList"))<< "\n";}
# get the next attribute
G("nextAttr") = nextattr(G("attrList"));
if(attrname(nextattr(G("attrList"))))
"output. txt"<< "3) next attribute of apple is: "
<< attrname(G("nextAttr"))<< "\n";
# get the list of values of the second attribute
G("valList") = attrvals(G("nextAttr"));
# print the first value's name
"output. txt"<< "4) first value of that attribute is: "
<< getstrval(G("valList"))<< "\n";
# print the second value of the second attribute
"output. txt"<< "5) second value of that attribute is: "
<< getstrval(nextval(G("valList")))<< "\n";

```
The output looks like this:

```
<img src="Image%20Files/attrvalout. gif" style="width: 421px; height: 159px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=421 height=159 border=1>

```

## See Also
[getconval](getconval.md), [getnumval](getnumval.md), [getsval](getsval.md), [getfltval](getfltval.md), [Knowledge Base Functions](Table_of_Knowledge_Base_Functions.md)


Original HTML help file: [getstrval](https://visualtext.org/help/getstrval.htm)
