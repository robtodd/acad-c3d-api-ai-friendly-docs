### Description

This is namespace Autodesk.AutoCAD.Customization.

### Dynamic-Link Library (DLL)

AcCui.dll

### Classes

| Class | Description |
| --- | --- |
| [AbstractRibbonSubPanel](AbstractRibbonSubPanel.md) | This is the base class of RibbonRowPanel and RibbonFoldPanel. It is mostly for internal use except for providing some common... [more](AbstractRibbonSubPanel.md) |
| [AcceleratorCollection](AcceleratorCollection.md) | This class contains a collection of accelerators. |
| [AliasCollection](AliasCollection.md) | This class provides a collection for aliases. |
| [ButtonGroup](ButtonGroup.md) | This class defines a group that contains button items. This group is either a `MouseButtonGroup` or a `DigitizerButtonGroup`. |
| [ButtonGroupCollection](ButtonGroupCollection.md) | This is the base class for collections of mouse and digitizer button groups. |
| [ButtonItem](ButtonItem.md) | This class represents a menu item that references a macro. It is used by both mouse buttons and tablet buttons.... [more](ButtonItem.md) |
| [ButtonItemCollection](ButtonItemCollection.md) | This class provides a collection for `ButtonItem` objects. |
| [CuiFileCollectionBase](CuiFileCollectionBase.md) | This is the base class for CUI file collections. |
| [CUISharedUtil](CUISharedUtil.md) | This is class Autodesk.AutoCAD.Customization.CUISharedUtil. |
| [CustomizationCollection](CustomizationCollection.md) | This is the base class for all collections within the CUI file. |
| [CustomizationElement](CustomizationElement.md) | This is the base class for `CUISerializer` elements that can be versioned. |
| [CustomizationReference](CustomizationReference.md) | This is the base class for elements that reference `MenuMacro` objects. |
| [CustomizationSection](CustomizationSection.md) | This class represents the root element of the CUI file. This element contains the `HeaderSection` and `MenuGroup` elements, as well... [more](CustomizationSection.md) |
| [DigitizerButtonGroupCollection](DigitizerButtonGroupCollection.md) | This class provides a collection for digitizer buttons. |
| [DoubleClickAction](DoubleClickAction.md) | This class provides access to the action that occurs on a double click. All constructors take a parent argument and... [more](DoubleClickAction.md) |
| [DoubleClickCmd](DoubleClickCmd.md) | This class provides access to the command that is launched by a double click action. |
| [DoubleClickCollection](DoubleClickCollection.md) | This class provides a collection of `DoubleClickAction` objects. |
| [DoubleClickDxfNameChangedEventArgs](DoubleClickDxfNameChangedEventArgs.md) | This class encapsulates arguments provided to the event that is fired when the DXF name of a double click action... [more](DoubleClickDxfNameChangedEventArgs.md) |
| [ElementBase](ElementBase.md) | This class provides an abstract base class from which all CUI elements are derived. |
| [FileOpenException](FileOpenException.md) | This exception can be thrown when opening a CUI file under certain circumstances (for instance, when the user does not... [more](FileOpenException.md) |
| [FileSaveException](FileSaveException.md) | This exception can be thrown when saving a CUI file under certain circumstances (for instance, when the user does not... [more](FileSaveException.md) |
| [ImageMenu](ImageMenu.md) | This class contains `ImageMenuItem` objects in the `ImageMenuItemCollection` . |
| [ImageMenuCollection](ImageMenuCollection.md) | This class provides a collection for `ImageMenu` objects. |
| [ImageMenuItem](ImageMenuItem.md) | This class represents a cell within an `ImageMenu` object. It references a macro that is used to execute a command.... [more](ImageMenuItem.md) |
| [ImageMenuItemCollection](ImageMenuItemCollection.md) | This class represents a collection of `ImageMenuItem` objects. |
| [ImageUpdatedEventArgs](ImageUpdatedEventArgs.md) | This class provides arguments supplied to the event that is fired when a `MenuMacro` image is updated. |
| [LspFileCollection](LspFileCollection.md) | This class provides a collection for LSP files that are loaded with the CUI file. |
| [MacroCollection](MacroCollection.md) | This class provides a collection for menu `Macro` objects. |
| [MacroGroup](MacroGroup.md) | This class contains a collection of macros within a `MenuGroup`. |
| [MacroGroupCollection](MacroGroupCollection.md) | This class provides a collection of `MacroGroup` objects. |
| [MacroNameChangedEventArgs](MacroNameChangedEventArgs.md) | This class represents arguments passed for the event that is fired when the name of a `MenuMacro` is updated. |
| [MacroUIDChangedEventArgs](MacroUIDChangedEventArgs.md) | This class represents arguments passed for the event that fires when the ID of a `Macro` is updated. |
| [MenuAccelerator](MenuAccelerator.md) | This class represents a keyboard shortcut. All constructors take a parent argument and add the newly created item to the... [more](MenuAccelerator.md) |
| [MenuGroup](MenuGroup.md) | This class contains the collection of macro groups as well as all the sections of the menu file. It also... [more](MenuGroup.md) |
| [MenuGroupItemsCollection](MenuGroupItemsCollection.md) | This is the base class for collections within the `MenuGroup` . These collections contain items such as menus, toolbars, and... [more](MenuGroupItemsCollection.md) |
| [MenuGroupNameChangedEventArgs](MenuGroupNameChangedEventArgs.md) | This class represents arguments passed for the event that is fired when a `MenuGroup` name changes. |
| [MenuMacro](MenuMacro.md) | This class is referenced by all menu items that execute a command. All constructors take a parent argument and add... [more](MenuMacro.md) |
| [MenuMacroCollection](MenuMacroCollection.md) | This class provides a collection for `MenuMacro` objects. |
| [ObjectProperty](ObjectProperty.md) | This class represents the properties of an object. |
| [ObjectPropertyCategory](ObjectPropertyCategory.md) | This class represents the category of an object property. |
| [ObjectType](ObjectType.md) | This class represents each object type that needs to be customized for quick properties. |
| [ObjectTypeCollection](ObjectTypeCollection.md) | This class provides a collection for `ObjectType` objects. |
| [OverrideItem](OverrideItem.md) | This class represents a temporary override item. All constructors take a parent argument and add the newly created item to... [more](OverrideItem.md) |
| [Panel](Panel.md) | The Panel class contains two `ToolPanel` reference, one is on the above of another. It describes a `Dashboard` panel. |
| [PanelCollection](PanelCollection.md) | This class represents a collection of `Panel`s. |
| [PanelSet](PanelSet.md) | This class contains several Dashboard `Panel`s to be shown. |
| [PartialCuiFileCollection](PartialCuiFileCollection.md) | This class provides a collection for partial CUI files.This class only lists and controls the partial menu list stored... [more](PartialCuiFileCollection.md) |
| [PopMenu](PopMenu.md) | This class is used to define pull-down and shortcut menus and submenus. |
| [PopMenuCollection](PopMenuCollection.md) | This is the root collection of `PopMenu` elements. This contains both pull-down menus and context (right click) menus. |
| [PopMenuItem](PopMenuItem.md) | This class represents items in pull-down menus that execute macros or are separators. All constructors take a parent argument and... [more](PopMenuItem.md) |
| [PopMenuItemBase](PopMenuItemBase.md) | This is the base class from which `PopMenuItem` objects derive. |
| [PopMenuItemCollection](PopMenuItemCollection.md) | A collection of `PopMenuItems`. Items within this collection are all derived from `PopMenuItemBase`. The type of element returned... [more](PopMenuItemCollection.md) |
| [PopMenuRef](PopMenuRef.md) | This class is used to create a cascading submenu within another menu. It references another `PopMenu` by the UID that... [more](PopMenuRef.md) |
| [PropertyCollection](PropertyCollection.md) | This class represents a collection of properties. |
| [QuickAccessToolbar](QuickAccessToolbar.md) | Toolbar Class. ToolbarItems is the collection within this class that contains all the components that make up the toolbar. This... [more](QuickAccessToolbar.md) |
| [QuickAccessToolbarCollection](QuickAccessToolbarCollection.md) | QATToolbar Collection class. |
| [QuickAccessToolbarInternalParser](QuickAccessToolbarInternalParser.md) | This is class Autodesk.AutoCAD.Customization.QuickAccessToolbarInternalParser. |
| [RibbonButton](RibbonButton.md) | This class creates a ribbon button. |
| [RibbonCommandButton](RibbonCommandButton.md) | This class creates a ribbon button that references a menu macro. The menu macro is executed when the button is... [more](RibbonCommandButton.md) |
| [RibbonControl](RibbonControl.md) | The RibbonControl class encapsulates the ribbon controls. |
| [RibbonDataBoundDropDown](RibbonDataBoundDropDown.md) | This class encapsulates the RibbonDataBoundDropDown custom controls. |
| [RibbonDialogBoxLauncher](RibbonDialogBoxLauncher.md) | This class contains the menu macro that is launched when clicking the Panel Dialog Box Launcher. |
| [RibbonFoldPanel](RibbonFoldPanel.md) | Encapsulates the ribbon fold panel. The ribbon fold panel accepts as a child element only RibbonButton, RibbonCommandButton, RibbonSplitButton, RibbonToggleButton and... [more](RibbonFoldPanel.md) |
| [RibbonGalleryControl](RibbonGalleryControl.md) | The RibbonGalleryControl class encapsulates the ribbon gallery controls. |
| [RibbonItem](RibbonItem.md) | Base class from which all types of RibbonItem are derived. |
| [RibbonItemCollection](RibbonItemCollection.md) | This class is a collection of RibbonItem. |
| [RibbonPanelBreak](RibbonPanelBreak.md) |  |
| [RibbonPanelSource](RibbonPanelSource.md) | This class contains the panel definition for the panels. It contains the ribbon items of the panel. Multiple tabs can... [more](RibbonPanelSource.md) |
| [RibbonPanelSourceCollection](RibbonPanelSourceCollection.md) | Collection of RibbonPanelSource. |
| [RibbonPanelSourceReference](RibbonPanelSourceReference.md) | This class contains a reference to a RibbonPanelSource. |
| [RibbonPanelSourceReferenceCollection](RibbonPanelSourceReferenceCollection.md) | This class contains a collection of RibbonPanelSourceReference. |
| [RibbonRoot](RibbonRoot.md) | Contains the collection of RibbonTabSource, the collection of RibbonPanelSource, and the collection of RibbonTabSelector defined by a menu file. There... [more](RibbonRoot.md) |
| [RibbonRowPanel](RibbonRowPanel.md) | This class is used to encapsulate a sub panel. |
| [RibbonSeparator](RibbonSeparator.md) | This class creates a ribbon separator |
| [RibbonSplitButton](RibbonSplitButton.md) | This class contains collections of ribbon command buttons |
| [RibbonTabSelector](RibbonTabSelector.md) | This class contains a collection of RibbonSelector tabs. There are no exposed constructors for RibbonTabSelector. The RibbonTabSelector is created automatically... [more](RibbonTabSelector.md) |
| [RibbonTabSelectorCollection](RibbonTabSelectorCollection.md) | This class contains a collection of RibbonTabSelector. |
| [RibbonTabSource](RibbonTabSource.md) | This class contains the panel definition for the ribbon tab. It contains the collection of panel references. |
| [RibbonTabSourceCollection](RibbonTabSourceCollection.md) | This class contains a collection of RibbonTabSource. |
| [RibbonToggleButton](RibbonToggleButton.md) | This class creates a ribbon toggle button. |
| [ScreenMenu](ScreenMenu.md) | This class represents the AutoCAD screen menu. |
| [ScreenMenuCollection](ScreenMenuCollection.md) | This class provides a collection for `ScreenMenu` objects. |
| [ScreenMenuItem](ScreenMenuItem.md) | This class represents an item in a screen menu that can be clicked to execute a macro. |
| [ScreenMenuItemCollection](ScreenMenuItemCollection.md) | This class represents a collection of `ScreenMenuItem` objects. |
| [ShortcutKeyChangedEventArgs](ShortcutKeyChangedEventArgs.md) | This class encapsulates the arguments for a `ShortcutKeyChanged` event. See also `ShortcutKeyChangeAction`. |
| [TabletMenu](TabletMenu.md) | This class represents one of four possible `TabletMenu` areas on a digitizer. It contains a `TabletMenuItemCollection` , which is an... [more](TabletMenu.md) |
| [TabletMenuCollection](TabletMenuCollection.md) | This class provides a collection of `TabletMenu` objects. |
| [TabletMenuItem](TabletMenuItem.md) | This class represents a cell, or item, in one of the four tablet menu areas. Each cell references a macro... [more](TabletMenuItem.md) |
| [TabletMenuItemCollection](TabletMenuItemCollection.md) | This class provides a collection for `TabletMenuItem` objects. |
| [TemporaryOverride](TemporaryOverride.md) | This class represents a temporary override in the tree view. It contains override items for key down and key up.... [more](TemporaryOverride.md) |
| [TemporaryOverrideCollection](TemporaryOverrideCollection.md) | This class provides a collection for `TemporaryOverride` objects. |
| [Toolbar](Toolbar.md) | This class represents a toolbar. |
| [ToolbarButton](ToolbarButton.md) | This class represents a toolbar button. |
| [ToolbarCollection](ToolbarCollection.md) | This class provides a collection for `Toolbar` objects. |
| [ToolbarControl](ToolbarControl.md) | This class represents a control element in a toolbar. The list of possible control elements is limited to those specified... [more](ToolbarControl.md) |
| [ToolbarFlyout](ToolbarFlyout.md) | This class represents a toolbar flyout. |
| [ToolbarItemBase](ToolbarItemBase.md) | This is the base class from which all toolbar items derive. |
| [ToolbarItemCollection](ToolbarItemCollection.md) | This class provides a collection for `ToolbarItemBase`. |
| [ToolbarNameChangedEventArgs](ToolbarNameChangedEventArgs.md) | This class encapsulates arguments passed to the event that is fired when the name of a toolbar is updated. |
| [ToolPanel](ToolPanel.md) | `ToolbarItems` is the collection within this class that contains all the components that make up the `ToolPanel`. This collection... [more](ToolPanel.md) |
| [ToolPanelCollection](ToolPanelCollection.md) | This class represents a collection of `ToolPanel`s. |
| [ToolPanelNameChangedEventArgs](ToolPanelNameChangedEventArgs.md) | These events are fired when a `ToolPanel`'s name is updated. |
| [ToolPanelRef](ToolPanelRef.md) | `ToolPanelRef` is used to refer to the upper tool panel or lower tool panel in a Dashboard panel. |
| [ToolTip](ToolTip.md) | This class represents tooltip information for commands. |
| [ToolTipContent](ToolTipContent.md) | Represents content in the `ToolTip` class. |
| [Util](Util.md) | This class contains simple utility methods. |
| [VersionableElement](VersionableElement.md) | This is an abstract base class.The `ModifiedRevision` property represents the last version of AutoCAD that modified this element. This... [more](VersionableElement.md) |
| [Workspace](Workspace.md) | This class represents an AutoCAD workspace. |
| [WorkspaceCollection](WorkspaceCollection.md) | This class provides a collection for Workspace objects. |
| [WorkspaceDockableWindow](WorkspaceDockableWindow.md) | This class encapsulates dockable window settings within a workspace |
| [WorkspaceDockableWindowCollection](WorkspaceDockableWindowCollection.md) | This class provides a collection for dockable window settings within a workspace. |
| [WorkspacePopMenu](WorkspacePopMenu.md) | This class encapsulates `PopMenu` settings within a workspace. |
| [WorkspacePopMenuCollection](WorkspacePopMenuCollection.md) | This class provides a collection for `PopMenu` settings within a workspace. |
| [WorkspaceQuickAccessToolbar](WorkspaceQuickAccessToolbar.md) | QATToolbar settings within a workspace.All constructors take a parent argument and will add the created item to the parent.... [more](WorkspaceQuickAccessToolbar.md) |
| [WorkspaceRibbonPanelCollection](WorkspaceRibbonPanelCollection.md) |  |
| [WorkspaceRibbonTabCollection](WorkspaceRibbonTabCollection.md) | Collection of WorkspaceRibbonTab. |
| [WorkspaceToolbar](WorkspaceToolbar.md) | This class contains settings for a toolbar within a workspace. |
| [WorkspaceToolbarCollection](WorkspaceToolbarCollection.md) | This class provides a collection for `WorkspaceToolbar` objects. |
| [WSRibbonPanelSourceReference](WSRibbonPanelSourceReference.md) | This class stores the panel settings within a workspace. This class stores the unique identification string corresponding to the RibbonPanelSource.... [more](WSRibbonPanelSourceReference.md) |
| [WSRibbonRoot](WSRibbonRoot.md) | Contains the Ribbon settings and the collection of WSRibbonTabSourceReference objects in the workspace. There are no exposed constructors for WSRibbonRoot.... [more](WSRibbonRoot.md) |
| [WSRibbonTabSourceReference](WSRibbonTabSourceReference.md) |  |
| [WSToolbarChangedEventArgs](WSToolbarChangedEventArgs.md) | This class encapsulates arguments passed to the event that fires when settings are changed for a workspace toolbar. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [ApplicationAndDrawingStatusBarsToggle](ApplicationAndDrawingStatusBarsToggle.md) | An enum of possible values for application and drawing status bars. |
| [BUTTONPREFIX](BUTTONPREFIX.md) | This enum distinguishes a `ButtonGroup` as either an AUX (mouse button) or a BUTTONS (digitizer button) group. |
| [ContextualTabDisplayType](ContextualTabDisplayType.md) | This enumeration defines the display of contextual tabs. |
| [ControlType](ControlType.md) | This enum lists available toolbar controls. |
| [DefaultDisplay](DefaultDisplay.md) | This enum specifies the possible values for a default display: AddToWorkspace or DoNotAddToWorkspace. |
| [DockableWindowOrient](DockableWindowOrient.md) | This class provides an enum of possible values for a dockable window's orientation. |
| [DockedFloatingIgnoreToggle](DockedFloatingIgnoreToggle.md) | This class provides an enum of dockable toolbar states. |
| [GalleryDisplayMode](GalleryDisplayMode.md) | This enum is used by the RibbonGallery control to determine the display mode of the gallery. |
| [MacroType](MacroType.md) | This enum describes `MenuMacro` categories. |
| [ModelLayoutIgnoreToggle](ModelLayoutIgnoreToggle.md) | This enum specifies the possible values for model/layout/ignore. |
| [OnOffIgnoreToggle](OnOffIgnoreToggle.md) | This class provides an enum of values on, off, and ignore. |
| [Orientation](Orientation.md) | An enum of possible values for orientation. |
| [OverrideKeyState](OverrideKeyState.md) | This enum elaborates the key state of a `TemporaryOverride` . |
| [PanelPosition](PanelPosition.md) | An enum of possible values for a toolbar's position in a dashboard panel. |
| [QuickAccessToolbarOrientation](QuickAccessToolbarOrientation.md) | An enum of possible values for the orientation (location) of the Quick Access Toolbar. |
| [RibbonAutoHideMode](RibbonAutoHideMode.md) |  |
| [RibbonButtonStyle](RibbonButtonStyle.md) | This enum sets the display mode for the button to display: a large icon and text, a small icon and... [more](RibbonButtonStyle.md) |
| [RibbonFoldPanelItemSize](RibbonFoldPanelItemSize.md) | This enum represents the size of the ribbon item in RibbonFoldPanel |
| [RibbonFoldPanelResizeStyle](RibbonFoldPanelResizeStyle.md) | This enum is used to specify the resize style for ribbon fold panels. |
| [RibbonImageSize](RibbonImageSize.md) | Specifies the image size. |
| [RibbonItemSize](RibbonItemSize.md) | This enum represents the size of the RibbonItem. |
| [RibbonLockModes](RibbonLockModes.md) | Defines the way the ribbon is locked. |
| [RibbonPanelOrient](RibbonPanelOrient.md) | This enum specifies possible values for the orientation of a RibbonPanel: Docked or Floating. |
| [RibbonPanelResizeStyle](RibbonPanelResizeStyle.md) |  |
| [RibbonRowPanelResizeStyle](RibbonRowPanelResizeStyle.md) | This enum is used to specify the resize style for RibbonRowPanel. |
| [RibbonSeparatorStyle](RibbonSeparatorStyle.md) | This enum defines the way ribbons are separated: Line or Spacer. |
| [RibbonSplitButtonBehavior](RibbonSplitButtonBehavior.md) | Enum of possible values for split button behavior. |
| [RibbonSplitButtonListStyle](RibbonSplitButtonListStyle.md) | Enum of possible values for split button list style. |
| [ShortcutKeyChangeAction](ShortcutKeyChangeAction.md) | This class represents the event that is fired when the name or the key of a shortcut key is changed.... [more](ShortcutKeyChangeAction.md) |
| [ToolbarOrient](ToolbarOrient.md) | This enum provides the possible values for the orientation of a toolbar. |
| [ToolbarVisible](ToolbarVisible.md) | This enum provides the possible values for the visibility of a toolbar. |
| [UpdateType](UpdateType.md) | This is record Autodesk.AutoCAD.Customization.UpdateType. |
| [Version](Version.md) | A `VersionableElement` can be set to one of the release values in this enum with the exception of `Unknown`.... [more](Version.md) |
| [YesNoIgnoreToggle](YesNoIgnoreToggle.md) | This enum provides yes/no/ignore values. |

### Interfaces

| Interface | Description |
| --- | --- |
| [ICustomizationContainer](ICustomizationContainer.md) | This interface implemented by all elements that contain a `CustomizationCollection`. |
| [IHostServices](IHostServices.md) | This interface, which is used by *AcCui.dll*, lets stand-alone applications register methods that provide support similar to that provided... [more](IHostServices.md) |
| [IImageContainer](IImageContainer.md) | This interface is implemented by elements that need to send notification when their image is updated. |
| [IReference](IReference.md) | This interface is implemented by all elements that reference a macro. |
| [IShortcutKeyCombo](IShortcutKeyCombo.md) | This interface is implemented by shortcut keys ( `MenuAccelerator` and `TemporaryOverride` objects). |
