### Description

This is namespace Autodesk.AutoCAD.Windows.ToolPalette.

### Dynamic-Link Library (DLL)

AcMgd.dll and AcTcMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [Catalog](Catalog.md) | This .NET class wraps the `AcTcCatalog` ObjectARX class. `Catalog` encapsulates the catalog item in the tool catalog. |
| [CatalogItem](CatalogItem.md) | This .NET class wraps the `AcTcCatalogItem` ObjectARX class.`CatalogItem` is the base class for all catalog items. It encapsulates an... [more](CatalogItem.md) |
| [CatalogItemCollection](CatalogItemCollection.md) | This collection provides a container for catalog items. |
| [CatalogSet](CatalogSet.md) | This .NET class wraps the `AcTcCatalogSet` ObjectARX class. `CatalogSet` class stores and manages a collection of catalogs. The catalogs are... [more](CatalogSet.md) |
| [Category](Category.md) | This .NET class wraps the `AcTcCategory` ObjectARX class. `Category` encapsulates the category item in the tool catalog. |
| [CustomToolBase](CustomToolBase.md) | This abstract class defines a general custom tool that can be used to implement any type of tool supported by... [more](CustomToolBase.md) |
| [FlyoutEntryAttribute](FlyoutEntryAttribute.md) | This attribute identifies flyout entries. |
| [Image](Image.md) | This .NET class wraps the `AcTcImage` ObjectARX class.`Image` provides functionality for loading, saving, and rendering BMP, JPG, GIF, and... [more](Image.md) |
| [ImageInfo](ImageInfo.md) | This .NET class wraps the `ACTC_IMAGE_INFO` ObjectARX struct.`ACTC_IMAGE_INFO` Contains information that is used to load an `Image` object's image.... [more](ImageInfo.md) |
| [ImageList](ImageList.md) | This .NET class wraps the `AcTcImageList` ObjectARX class.`ImageList` is used to manage the images associated with a catalog item.... [more](ImageList.md) |
| [Package](Package.md) | This .NET class wraps the `AcTcPackage` ObjectARX class.`Package` encapsulates the package item in the tool catalog. |
| [Palette](Palette.md) | This .NET class wraps the `AcTcPalette` ObjectARX class.This class represents a palette window. A palette window exists in a... [more](Palette.md) |
| [PerPropertyBrowsingEntryAttribute](PerPropertyBrowsingEntryAttribute.md) | This class encapsulates properties of `IPerPropertyBrowsing` objects implemented for a tool palette. |
| [Scheme](Scheme.md) | This .NET class wraps the `AcTcScheme` ObjectARX class.The `Scheme` class is used to store and manage a tool palette... [more](Scheme.md) |
| [SchemeCollection](SchemeCollection.md) | This collection encapsulates the schemes currently owned by the `ToolPaletteManager` object. |
| [StockTool](StockTool.md) | This .NET class wraps the `AcTcStockTool` ObjectARX class.`StockTool` represents a registered stock tool. Stock tool information is stored in... [more](StockTool.md) |
| [TargetProductInfo](TargetProductInfo.md) | This .NET class wraps the `ACTC_TARGET_PRODUCT_INFO` ObjectARX struct.`ACTC_TARGET_PRODUCT_INFO` is used to define data needed by entries in an `CatalogItem... more` |
| [Tool](Tool.md) | This .NET class wraps the AcTcTool ObjectARX class.`Tool` encapsulates the tool item in the tool catalog. |
| [ToolAttribute](ToolAttribute.md) | This class contains a tool's name and the name of its image. |
| [ToolPaletteManager](ToolPaletteManager.md) | This .NET class wraps the `AcTcManager` ObjectARX class.`ToolPaletteManager`, the tool manager, contains and manages stock tool and workspace... [more](ToolPaletteManager.md) |
| [ToolReactorManager](ToolReactorManager.md) | This is class Autodesk.AutoCAD.Windows.ToolPalette.ToolReactorManager. |
| [Util](Util.md) | This is class Autodesk.AutoCAD.Windows.ToolPalette.Util. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AccessRight](AccessRight.md) | This .NET class wraps the `AccessRight` ObjectARX class. Specifies catalog item access rights. |
| [AcTcSettings](AcTcSettings.md) | This is record Autodesk.AutoCAD.Windows.ToolPalette.AcTcSettings. |
| [CatalogItemType](CatalogItemType.md) | This .NET class wraps the `CatalogItemType` ObjectARX class. CatalogItemType enumerates types of items that may be found in a tool... [more](CatalogItemType.md) |
| [CatalogTypeFlags](CatalogTypeFlags.md) | This .NET enum wraps the `AcTc::CatalogType` ObjectARX enum.CatalogType enumerates types of tool catalogs. |
| [ContextMenuMode](ContextMenuMode.md) | This enum defines contexts from which a tool palette context menu might be launched. |
| [DownloadFlags](DownloadFlags.md) | This .NET enum wraps the `AcTc.DownloadOption` ObjectARX enum. `.DownloadOption` provides options for downloading catalog items. |
| [DrawImageOption](DrawImageOption.md) | This enum defines possible styles that can be used to render an image in a tool palette.`Image.Render` function is... [more](DrawImageOption.md) |
| [ExecutionContext](ExecutionContext.md) | This .NET class wraps the `ExecutionContext` ObjectARX class. `ExecutionContext` contains values that indicate how a Tool Palette tool is launched.... [more](ExecutionContext.md) |
| [ImageOptionFlags](ImageOptionFlags.md) | Image option flags. |
| [ImageType](ImageType.md) | This .NET enum wraps the `ImageType` ObjectARX enum.`ImageType` enumerates the types of image formats that may be contained by... [more](ImageType.md) |
| [ItemOptionFlags](ItemOptionFlags.md) | This .NET enum wraps the `AcTc.ItemOption` ObjectARX enum. |
| [LoadFlags](LoadFlags.md) | This .NET enum wraps the `AcTc.LoadOption` ObjectARX enum.It enumerates options for loading catalog item data. |
| [RefreshFlags](RefreshFlags.md) | This .NET enum wraps the `AcTc.RefreshOption` ObjectARX enum.`RefreshFlags` specifies options for refreshing tool catalog items. |
| [ReturnStatus](ReturnStatus.md) | This enum lists possible return status values for tool palette context menus. |
| [SaveFlags](SaveFlags.md) | This .NET enum wraps the `AcTc.SaveOption` ObjectARX enum.It enumerates options for saving catalog item data. |
| [ToolEditFlags](ToolEditFlags.md) | This enum lists types of tool edit operations. |
| [ToolType](ToolType.md) | This .NET enum wraps the `ToolType` ObjectARX enum. `ToolType` enumerates possible tool types. |
| [TPOperationFlag](TPOperationFlag.md) | This is record Autodesk.AutoCAD.Windows.ToolPalette.TPOperationFlag. |

### Interfaces

| Interface | Description |
| --- | --- |
| [IAcadStockTool](IAcadStockTool.md) | This .NET class wraps the `IAcadStockTool` ObjectARX class.`IAcadStockTool` is defined by the framework. Tool writers implement this interface in... [more](IAcadStockTool.md) |
| [IAcadTool](IAcadTool.md) | This .NET class wraps the `IAcadToo`l ObjectARX class.`IAcadTool` interface provides the primary communication channel between the tool palette... [more](IAcadTool.md) |
| [IAcadToolContextMenu](IAcadToolContextMenu.md) | This .NET class wraps the `IAcadToolContextMenu` ObjectARX class.The stock tool implements `IAcadToolContextMenu` interface if it wants to customize the... [more](IAcadToolContextMenu.md) |
| [IAcadToolDragSource](IAcadToolDragSource.md) | This .NET class wraps the `IAcadToolDragSource` ObjectARX class.A stock tool implements `IAcadToolDragSource` interface to receive notification when the tools... [more](IAcadToolDragSource.md) |
| [IAcadToolDropTarget](IAcadToolDropTarget.md) | This .NET class wraps the `IAcadToolDropTarget` ObjectARX class.A stock tool implements `IAcadToolDropTarget` interface to handle objects dragged and dropped... [more](IAcadToolDropTarget.md) |
| [IAcadToolFlyoutShape](IAcadToolFlyoutShape.md) | This .NET class wraps the `IAcadToolFlyoutShape` ObjectARX class.`IAcadToolFlyoutShape` provides access to the ID of the flyout tool that is... [more](IAcadToolFlyoutShape.md) |
| [IAcadToolProperties](IAcadToolProperties.md) | This .NET class wraps the `IAcadToolProperties` ObjectARX class.`IAcadToolProperties` can be used by the tool's COM object to get and... [more](IAcadToolProperties.md) |
| [IAcPiCategorizeProperties](IAcPiCategorizeProperties.md) | This .NET class wraps the `IAcPiCategorizeProperties` ObjectARX class.Objects and commands implement `IAcPiCategorizeProperties` to categorize static and dynamic properties for... [more](IAcPiCategorizeProperties.md) |
| [IAcPiPropertyDisplay](IAcPiPropertyDisplay.md) | This .NET class wraps the `IAcPiPropertyDisplay` ObjectARX class.Objects and commands implement `IAcPiPropertyDisplay` to customize display properties on a per-property... [more](IAcPiPropertyDisplay.md) |
| [IAcPiPropertyUnspecified](IAcPiPropertyUnspecified.md) | This .NET class wraps the `IAcPiPropertyUnspecified` ObjectARX class.`IAcPiPropertyUnspecified` is implemented by a property that can have a "No Default"... [more](IAcPiPropertyUnspecified.md) |
| [IDropTarget](IDropTarget.md) | This class provides .NET access to the `IDropTarget` COM interface. For more information, see /c>. |
| [IOPMPropertyDialog](IOPMPropertyDialog.md) | This .NET class wraps the `IOPMPropertyDialog` ObjectARX class.The `IOPMPropertyDialog` interface provides a method that enables the message handler of... [more](IOPMPropertyDialog.md) |
| [IOPMPropertyExtension](IOPMPropertyExtension.md) | This .NET class wraps the `IOPMPropertyExtension` ObjectARX class.`IOPMPropertyExtension` contains a variety of Properties, window-specific functionality. |
| [IPerPropertyBrowsing](IPerPropertyBrowsing.md) | `IPerPropertyBrowsing` is a standard Microsoft interface. See the Microsoft documentation for a detailed explanation. It is typically used by property... [more](IPerPropertyBrowsing.md) |

### Structures

| Structure | Description |
| --- | --- |
| [AcTcToolReactorImpl](AcTcToolReactorImpl.md) | This is record Autodesk.AutoCAD.Windows.ToolPalette.AcTcToolReactorImpl. |
| [POINTL](POINTL.md) | This .NET struct wraps the `POINTL` struct of the Windows API. Gives the current cursor coordinates in screen coordinates, whether... [more](POINTL.md) |
| [tagCADWORD](tagCADWORD.md) | This is class Autodesk.AutoCAD.Windows.ToolPalette.tagCADWORD. |
| [tagCALPOLESTR](tagCALPOLESTR.md) | This is class Autodesk.AutoCAD.Windows.ToolPalette.tagCALPOLESTR. |
| [ToolItemInfo](ToolItemInfo.md) | This is record Autodesk.AutoCAD.Windows.ToolPalette.ToolItemInfo. |

### Topics

| Topic | Description |
| --- | --- |
| [Autodesk.AutoCAD.Windows.ToolPalette.ImageList.Add@Image](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-Autodesk_AutoCAD_Windows_ToolPalette_ImageList_Add_Image.html) | Appends the new image as the last image of the list. While adding an image to the list, the image... [more](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-Autodesk_AutoCAD_Windows_ToolPalette_ImageList_Add_Image.html) |

### Types

| Type | Description |
| --- | --- |
| [DragHandler](DragHandler.md) | This is type Autodesk.AutoCAD.Windows.ToolPalette.DragHandler. |
| [DropPointHandler](DropPointHandler.md) | This is type Autodesk.AutoCAD.Windows.ToolPalette.DropPointHandler. |
| [PickHandler](PickHandler.md) | This is type Autodesk.AutoCAD.Windows.ToolPalette.PickHandler. |

[Types](https://help.autodesk.com/cloudhelp/2026/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-_Autodesk_AutoCAD_Windows_ToolPalette_14_Types.html)
