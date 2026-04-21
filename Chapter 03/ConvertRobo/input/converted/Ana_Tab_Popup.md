
# <a NAME=Ana_Tab_Popup></a>Ana Tab Popup
The Ana Tab Popup menu is launched by right clicking in the Ana Tab Window. 

<img src="VisualText_Interface/Popups/ana_tab_popup. gif" x-maintain-ratio=TRUE style="width: 266px; height: 312px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=266 height=312 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| <a HREF="#Add_Submenu" style="font-weight: bold;"><span style="font-weight: bold;">Add</span></a>| Submenu for adding a pass to the analyzer sequence*. *(See below.)|
| **Attributes**| Launches theAttribute Editor dialog and displays the attributes belonging to the selected pass' concept in the KB.  (Note that the entire analyzer sequence is in the KB. ) User has option to delete,  add or change names of attributes and values.  It is recommended not to alter system attributes such as algo,  data,  active and type. |
| **Delete**| Deletes the selected pass from the analyzer sequence. |
| **Duplicate**| Creates a new pass immediately following and identical to a selected pass in the analyzer sequence. |
| **Edit Pass File**| Opens the pass file of the selected pass in the Workspace.  (This is the same as double clicking on a pass in the analyzer sequence. )You should not try to edit automatically generated rules in a pass file. The edits will not be saved when you regenerate the rules. |
| **Highlight Matches**| Highlights words or phrases in a text file matching selected pass in the Ana Tab or selected concept in the Gram Tab.  Must be selected before an analyzer is run over text. |
| <a HREF="#view_submenu" style="font-weight: bold;"><span style="font-weight: bold;">View</span></a>| Submenu for viewing parse trees and other windows relating to the current pass.  (See below.)|
| <a HREF="#archive_submeu" style="font-weight: bold;"><span style="font-weight: bold;">A</font><font style="color: #0000ff; font-weight: bold;" color=#0000FF>na </span><span style="font-weight: bold;">Archive</span>| Submenu for archiving the analyzer sequence and pass files.  (See below.)|
| **Properties**| Launches thePass Properties dialog for non-system passes.  (See below. )|
| **Help**| Launches the VisualText Help documentation. |





## <a NAME=Add_Submenu></a>Add Submenu
<img src="VisualText_Interface/Popups/ana_tab_popup_add. gif" style="width: 223px; height: 202px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=223 height=202 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| **Folder**| Creates a folder for organizing passes.  (Currently unavailable.)|
| <a HREF="#add_library_pass_submenu" style="font-weight: bold;"><span style="font-weight: bold;">Library Pass</span></a>| Submenu for selecting a pass file from an existing library of passes.  (See below.)|
| **Main**| Creates a pass that will be executed first. (Currently unavailable.)|
| **New Pass**| Creates a new pass and empty pass file. |
| **Pass from File**| Launches an Open dialog to navigate to and select existing pass file.  Creates a new pass in the analyzer sequence associating the existing pass file with it. |
| **Stub**| Creates a stub region,  simultaneously adding a stub concept in theGram Tab. |
| <a HREF="#Add_top_level_submenu" style="font-weight: bold;"><span style="font-weight: bold;">Top Level</span></a>| Submenu for adding passes.  (See below.)|





## <a NAME=add_library_pass_submenu></a>Add Library Pass Submenu
<img src="VisualText_Interface/Popups/ana_tab_popup_add_librarypass. gif" x-maintain-ratio=TRUE style="width: 242px; height: 207px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=242 height=207 border=1>

The Library Pass Submenu allows users to add a new pass and to associate it with a pre-built pass file (or "library pass").  The contents of this submenu adjust dynamically,  depending on pass files that have been placed in the release folder **TextAI\VisualText\data\spec**.  Users may add their own favorite or generic pass files to this folder. The number next to the library pass indicates the number of passes in the library pass sequence. For more information on the default library passes provided with VisualText,  see[Library Passes](VisualText_Basics/Library_Passes.md). 




## <a NAME=Add_top_level_submenu></a>Add Top Level Submenu
<img src="VisualText_Interface/Popups/ana_tab_popup_add_toplevel. gif" style="width: 322px; height: 201px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=322 height=201 border=1>

The available menu items in **Add Top Level** function identically with those of the **Add **submenu.  This menu provides "hooks" for embedding sequences of passes within folders. 


## Add Top Level Library Pass Submenu
<img src="VisualText_Interface/Popups/ana_tab_popup_add_toplevel_librarypass. gif" x-maintain-ratio=TRUE style="width: 342px; height: 206px; border-left-style: Solid; border-left-width: 1px; border-right-style: Solid; border-right-width: 1px; border-top-style: Solid; border-top-width: 1px; border-bottom-style: Solid; border-bottom-width: 1px; float: none;" width=342 height=206 border=1>

This is identical with the **Add Library Pass** submenu.  It provides a hook for placing a library pass within a folder.  This will be in an upcoming release of VisualText™. The library passes in this submenu are discussed in[Library Passes](VisualText_Basics/Library_Passes.md). 


## <a NAME=view_submenu></a>View Submenu
<img src="VisualText_Interface/Popups/ana_tap_popup_view. gif" style="width: 224px; height: 203px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=224 height=203 border=1>



| **Menu Item**| **Description**|
| --- | --- |
| **Concept Tree**| Displays theconcept tree of a parsed document in the Workspace.  (Same as the View Concept Tree button. )|
| **Final Tree**| Displays the parse tree after the final pass of an analyzer sequence. |
| **Entire Tree**| Displays the full parse tree,  starting at the root,  assuming that the current selection in the Text Tab has been analyzed. |
| **Log**| Displays the text version of Entire Tree,  the parse tree for the currently selected pass. |
| **Tree Matches**| Displays portion of the parse tree matching selected pass in the analyzer sequence. |



## <a NAME=archive_submeu></a>Ana Archive Submenu
**Ana Archive** is used to view and create archives of the analyzer sequence either on remote servers or on local machines. Archiving is used to create quick backups of your work and to facilitate communication between developers working on the same analyzers. To set archiving preferences,  select **Preferences** under the File Menu and click on the **Archiving** tab. 

<img src="VisualText_Interface/Popups/ana_tab_popup_archive. gif" x-maintain-ratio=TRUE style="border: none; width: 233px; height: 76px; float: none;" width=233 height=76 border=0>



| **Menu Item**| **Description**|
| --- | --- |
| **Archive Local**| Launches a dialog box to create a local archive of the pass files in a zip file.  The name of the archive defaults to the name of the current analyzer,  suffixed with the current date and time. |
| Archive Remote| Launches a dialog box to create a remote archive of the current analyzer sequence in the Ana Tab. The name of the archive defaults to the name of the current analyzer suffixed with the current date and time. Archive is created on the remote server. |
| **View Local**| Displays local archives in the Ana Archive> View Local dialog.  Presents options to delete,  rename,  upload (send to server) or load into current analyzer Workspace. Listings in the archive can be sorted by clicking on column headers. |
| **View Remote**| Displays server archives in the Ana Archive> View Remote dialog.  Presents options to delete,  rename,  download (send to local archive) or load into current analyzer Workspace.  Listings in archive can be sorted by clicking on column headers. |



## <a NAME=pass_properties_dialog></a>Pass Properties Dialog
<img src="VisualText_Interface/Popups/ana_tab_popup_properties. gif" style="width: 246px; height: 234px; border-width: 1px; border-style: solid; margin-top: 0px; margin-bottom: 0px; margin-left: 0px; margin-right: 0px;" width=246 height=234 border=1>































| **Item**| **Description**|
| --- | --- |
| **Name**| Name of the pass file associated with the pass in the analyzer sequence. |
| **Type**| Type of algorithm for the pass.  Type can be either Pattern (for PAT algorithm) or Recursive (for REC algorithm)|
| **Active**| By default,  a pass is active indicating that it will not be skipped in the analyzer sequence.  Unselecting Active will cause the pass to be skipped during analysis. |
| **To End**| Makes passes after the current pass either active or inactive. |
| **All**| Makes all passes either active or inactive. |
| **From X to X**| Specifies a range of passes to make active or inactive. |
| **OK**| Confirms changes to the Pass Properties dialog. |
| **Cancel**| Closes the Pass Properties dialog. |




Original HTML help file: [Ana_Tab_Popup](https://visualtext.org/help/Ana_Tab_Popup.htm)
