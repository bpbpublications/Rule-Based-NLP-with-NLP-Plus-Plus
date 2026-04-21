
# Gram Tab Popup
The Gram Tab Popup menu is launched by right clicking in the Gram Tab Window. 

<img src="VisualText_Interface/Popups/gram_tab_popup0725. gif" x-maintain-ratio=TRUE style="border: none; width: 330px; height: 350px; float: none;" width=330 height=350 border=0>

The Gram Tab is used to construct a concept (or sample) hierarchy and to sample data from input files to the concept hierarchy. 



| **Menu Item**| **Description**|
| --- | --- |
| <a HREF="#add_submenu" style="font-weight: bold;">Add</a>| Submenu for adding concepts to the sample hierarchy.  (See below. )|
| **Delete**| Deletes selected concept from the sample hierarchy.|
| **Delete Children**| Deletes the children of a selected concept but keeps the concept itself.|
| **Find**| Finds selected concept across multiple files.  Results are displayed in the Find Window. |
| **Delete Samples**| Deletes the sample concepts associated with a rule concept or label concept.|
| <a HREF="#sample_file_submenu" style="font-weight: bold;">Sample File</a>| Submenu for importing and exporting sample files.  (See below. )|
| **Attributes**| Launches theAttribute Editor dialog and displays the attributes belonging to the selected item.  User has option to delete,  add or change names of attributes and values. |
| **Highlight Matches**| Highlights words or phrases in a text file matching selected concept in the sample hierarchy. |
| **<a NAME=MarkforGeneration>Mark for Generation**| Manually sets an attribute called Dirty on a concept so thatGenerate Dirty will apply to that concept and its descendants. |
| **Pass File**| Displays content of the pass file associated with selected concept.  Same effect as double clicking the concept. |
| **Properties**| DisplaysGram Concept Properties dialog showing rule generation properties for selected concept in the sample hierarchy.  When an attribute is set for a particular concept,  the attribute is inherited by all the descendants of the concept given the attribute.  For example,  when the Dirty attribute is set for a folder concept,  all concepts under the folder concept inherit the Dirty attribute. |
| **View Parse Tree**| Displays the parse tree of the currently selected text in the Workspace.  Same effect as selecting **Display Entire Tree** from theParse Tree Menu andView Parse Tree button from the Debug Tool. |
| <a HREF="#archive_submenu" style="font-weight: bold;">Gram Archive</a>| Submenu for archiving the sample hierarchy.  (See below. )|
| **Help**| Launches VisualText Help documentation. |



## <font style="color: #ff0000;" color=#FF0000><a NAME=add_submenu></a></font><font style="color: #008080;" color=#008080>Add Submenu</font>
<img src="VisualText_Interface/Popups/gram_tab_popup_add. gif" x-maintain-ratio=TRUE style="border: none; width: 196px; height: 270px; float: none;" width=196 height=270 border=0>



| **Menu Item**| **Description**|
| --- | --- |
| **Stub**| Adds a stub at the top (i. e. ,  leftmost) level of the sample hierarchy.  A stub concept is associated with a region of automatically generated passes in the analyzer sequence. |
| **Folder**| Adds a folder concept to the current stub concept or folder concept.  Folders are used to help organize the sample hierarchy. |
| **Rule**| Adds a rule concept to the current folder concept or stub concept. |
| **Label**| Adds a label concept to current rule concept.  Labels are used to organize subsamples of a given sample. |



## <font style="color: #008080;" color=#008080><a NAME=sample_file_submenu></a>Sample File Submenu</font>
<img src="VisualText_Interface/Popups/gram_tab_popup_samplefile. gif" x-maintain-ratio=TRUE style="border: none; width: 197px; height: 270px; float: none;" width=197 height=270 border=0>



| **Menu Item**| **Description**|
| --- | --- |
| **Export**| Creates a file containing all the samples of the currently selected rule concept.  Samples are added one per line. |
| **Import**| Reads a file containing samples into the currently selected rule concept.  Each line in the file should contain only one sample text. |





## <a NAME=archive_submenu></a>Gram Archive Submenu
**Gram Archive** is used to view and create archives of the Gram Hierarchy either on remote servers or on local machines. Archiving is used to create quick backups of your work and to facilitate communication between developers working on the same analyzers. To set archiving preferences,  select **Preferences** under the File Menu and click on the **Archiving** tab. 

<img src="VisualText_Interface/Popups/gram_tab_popup_archive. gif" x-maintain-ratio=TRUE style="border: none; width: 241px; height: 76px; float: none;" width=241 height=76 border=0>



| **Menu Item**| **Description**|
| --- | --- |
| **Archive Local**| Launches a dialog box to create a local archive of the current sample hierarchy,  including rule concepts and samples.  The name of the archive file defaults to the name of the current analyzer suffixed with the current date and time. |
| Archive Remote| Launches a dialog box to create a remote archive of the current sample hierarchy,  including rule concepts and samples.  The name of the archive file defaults to the name of the current analyzer suffixed with the current date and time. Archive is created on the remote server. |
| **View Local**| Displays local archives in the Gram Archive> View Local dialog.  Presents options to delete,  rename,  upload (send to server) or load into current analyzer Workspace. Listings in the archive can be sorted by clicking on column headers. |
| **View Remote**| Displays server archives in the Gram Archive> View Remote dialog.  Presents options to delete,  rename,  download (send to local archive) or load into current analyzer Workspace. Listings in the archive can be sorted by clicking on column headers. |






Original HTML help file: [Gram_Tab_Popup](https://visualtext.org/help/Gram_Tab_Popup.htm)
