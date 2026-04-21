
# Text Tab Popup
The Text Tab Popup menu is launched by right clicking in the Text Tab Window. 

<img src="VisualText_Interface/Popups/text_tab_popup. gif" x-maintain-ratio=TRUE style="border-width: 1px; border-style: solid; width: 278px; height: 409px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=278 height=409 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| <a HREF="#text_tab_popup_add" style="font-weight: bold;">Add| Submenu for adding new or existing text files to a project,  a new folder under a selected folder,  or a new top level folder.  (See below. )|
| **Attributes**| Launches theAttribute Editor dialog and displays the attributes belonging to the selected file or folder in the Text Tab.  User has option to delete,  add or change names of attributes and values. |
| **Move to Top Level**| Moves selected folder to the top level (i. e.  leftmost edge) of the Text Tab. |
| **Refresh**| Refreshes the Text Tab display. |
| **Delete**| Deletes selected file or folder in the Text Tab. |
| **Delete Children**| Deletes the children of a selected folder but keeps the folder itself. |
| **Delete Logs**| Deletes selected log file.  Each log file contains a representation of one pass of the analyzer sequence.  When archiving an analyzer by creating a zip file,  there's no need to save the intermediate parse files since these files can always be regenerated.  Delete Logs can be used to remove these files before archiving. |
| Dictionary| Submenu to perform dictionary related functions. (See below. )|
| **Edit/View**| Displays selected file in the Workspace.  Same effect as double clicking on the file. |
| **Rename**| Launches a dialog box to rename selected file or folder. |
| <a HREF="#text_tab_popup_tools" style="font-weight: bold;">Tools</a>| Submenu<ul> for accessing VisualText tools. (See below.)</ul>|
| <a name=web_interface>Go to Web Page| Opens a browser for selected html file. |
| **Update Webpage(s)**| Updates selected URL(s). |
| <a name=view_as_webpage>View As Webpage| Displays selected html file as a web page. |
| <a HREF="#text_tab_popup_archive" style="font-weight: bold;">Text Archive</a>| Submenu for archiving Text Tab files and folders.  (See below. )|
| **Run Analyzer**| Runs analyzer on selected file.  Same function as selecting theRun button on the Workspace Toolbar and **Run** from theAnalyzer Menu. |
| **Help**| Launches VisualText Help documentation. |



## <a NAME=text_tab_popup_add></a>Add Submenu
<img src="VisualText_Interface/Popups/TextTabPopup_Add. gif" x-maintain-ratio=TRUE style="border-width: 1px; border-style: solid; width: 246px; height: 73px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=246 height=73 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| **Existing Text File**| Displays Open dialog to select path and name of existing file. |
| **Folder**| Displays prompt to enter new folder name. |
| **New Text File**| Displays prompt to enter new file name. |
| **Top Level**| Submenu for adding a folder or file to the top level (i. e.  leftmost edge) of the Text Tab. |



## <a NAME=text_tab_add_topLevel></a>Add Top Level Submenu
<img src="VisualText_Interface/Popups/TextTabPopup_Add_TopLevel. gif" x-maintain-ratio=TRUE style="border-width: 1px; border-style: solid; width: 229px; height: 107px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=229 height=107 border=1>

Add an existing file,  a new file,  or a folder to the top level of the Text Tab.  The items in this menu are analogous to the items in the **Text Tab Popup Add **menu. 


## <a name=dictionary_submenu></a>Dictionary Submenu
The Dictionary menu option allows you to perform dictionary related functions. 

<img src="VisualText_Interface/Popups/text_tab_dictionary. gif" x-maintain-ratio=TRUE style="border-width: 1px; border-style: solid; width: 220px; height: 73px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=220 height=73 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| **Add Words**| Adds the words in a selected file to the dict hierarchy in the Knowledge Base. Only single words can be added to the dictionary. (If a word list contains a phrase,  only the first word of the phrase is added. )File name and words added to the dict hierarchy are displayed in the Log Window. |
| Lookup| Selecting Lookup displays the online dictionaries specified in the Dictionary Lookup Preferences tab. Selecting an option in the Lookup menu starts a search in the online dictionary source. SeeDictionary Lookup for more information on using this tool. |





## <a NAME=text_tab_popup_tools></a>Tools Submenu
<img src="VisualText_Interface/Popups/text_tab_popup_tool. gif" x-maintain-ratio=TRUE style="border-width: 1px; border-style: solid; width: 247px; height: 147px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=247 height=147 border=1>





| **Menu Item**| **Description**|
| --- | --- |
| <a name=ascii_tool>**ASCII Table**| Displays theASCII Table.  ASCII Table displays the decimal and hexadecimal numbers and their corresponding ASCII characters. |
| Character Viewer| Displays theCharacter Viewer for the selected file.  Character Viewer shows the line number,  cumulative count of total characters seen per line,  characters on a line,  and ASCII characters for each line of text in selected file.  Under each line is the hexadecimal value of each character above it. |
| <a name=diction>**Dictionize**| Activates theDictionize Tool. |
| Email Tool| Launches theEmail Tool.  Email Tool enables sending email directly from the VisualText interface. |
| Hex Viewer| Launches theHex Viewer. |
| <a name=jumble_tool>**Jumble**| Activates theJumble Tool. This tool jumbles the letters in words in a text file. This tool is useful when looking for structural clues in a text,  since it removes distracting content. Paragraph and sentence structure are preserved. |
| <a name=mask_tool>**Mask**| Activates theMask Tool. This tool takes alphabetic content of a text with strings of the single letter 'a',  but leaves the form,  the non-alphabetic structure,  including punctuation and white spaces.  This tool is useful when looking for structural clues in a text,  since it removes distracting content. |
| Text File Info| Displays theText File Info dialog.  This tool provides statistics about the selected text file,  including creation date,  character,  word and line counts. |





## <a NAME=text_tab_popup_archive></a>Text Archive Submenu
**Text Archive** is used to view and create archives of the text files in the Text Tab either on remote servers or on local machines. Archiving is used to create quick backups of your work and to facilitate communication between developers working on the same analyzers. To set archiving preferences,  select **Preferences** under the File Menu and click on the **Archiving** tab. 

<img src="VisualText_Interface/Popups/text_tab_popup_archive. gif" x-maintain-ratio=TRUE style="border-style: none; border: none; width: 244px; height: 76px; float: none;" width=244 height=76 border=0>



| **Menu Item**| **Description**|
| --- | --- |
| **Archive Local**| Launches a dialog box to create a local archive of the current files and folders in the Text Tab hierarchy.  The name of the archive defaults to the name of the current analyzer suffixed with the current date and time. |
| Archive Remote| Launches a dialog box to create a remote archive of files the Text Tab.  The name of the archive file defaults to the name of the current analyzer suffixed with the current date and time. Archive is created on the remote server. |
| **View Local**| Displays local archives in the Text Archive> View Local dialog.  Presents options to delete,  rename,  upload (send to server) or load into current analyzer Workspace. Listings in archive can be sorted by clicking on column headers. |
| **View Remote**| Displays server archives in the Text Archive> View Remote dialog.  Presents options to delete,  rename,  download (send to local archive) or load into current analyzer Workspace. Listings in the archive can be sorted by clicking on column headers. |


































Original HTML help file: [Text_Tab_Popup](https://visualtext.org/help/Text_Tab_Popup.htm)
