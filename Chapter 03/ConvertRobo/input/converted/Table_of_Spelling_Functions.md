
# Table of Spelling Functions
The NLP++ functions used to check spelling are listed here in table form for easy reference. For examples of these functions,  refer to the individual function pages included in the Spelling Functions section. 

Return types can be **STR** (string),  **INT** (integer) or **BOOL** (Boolean). Boolean type is currently implemented by integer **1** (or non-zero) for **true** and **0** for **false**. 



| <span style="font-weight: bold;">FUNCTION NAME</span>| <span style="font-weight: bold;">RETURNS</span>| <span style="font-weight: bold;">DESCRIPTION</span>|
| --- | --- | --- |
| **spellcandidates(wordstr)**| **STR**| Make a list of space separated candidates for spell-correcting given word. |
| **spellcorrect(wordstr)**| **STR**| Correct spelling of word.  If word is not known,  returns best spelling guess. |
| **spellword(wordstr)**| **BOOL**| Check if word is a known English word. |
| **strspellcandidate(wordstr, liststr)**| **STR**| Select best spell-correct candidate for a word,  given a list of space-separated candidates (as returned by spellcandidates,  e. g. )|
| **strspellcompare(str1, str2)**| **INT**| Measure spelling "distance" between two given words.  The smaller the number,  the fewer the corrections to get from one to the other. |



## See Also
[Special Functions](Table_of_Special_Functions.md),
[Knowledge Base Functions](Table_of_Knowledge_Base_Functions.md),
[Formatting and I/O Functions](Table_of_Formatting_and_I_O_Functions.md),
[Parse Tree Functions](Table_of_Parse_Tree_Functions.md),
[String Functions](Table_of_String_Functions.md)



Original HTML help file: [Table_of_Spelling_Functions](https://visualtext.org/help/Table_of_Spelling_Functions.htm)
