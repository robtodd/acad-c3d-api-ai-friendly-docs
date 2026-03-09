### Description

This is namespace Autodesk.AutoCAD.ApplicationServices.

### Dynamic-Link Library (DLL)

AcCoreMgd.dll and AcMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [Application](Application.md) | The `Application` object is the root object of the AutoCAD .NET API.From the `Application` object, you can access the... [more](Application.md) |
| [BeginCloseAllEventArgs](BeginCloseAllEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.BeginCloseAllEventArgs. |
| [BeginExtractionEventArgs](BeginExtractionEventArgs.md) | This class provides data for the `BeginExtraction` event of the `Application.Core` class.**Note:** For APS Design Automation Use only. |
| [BeginQuitEventArgs](BeginQuitEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.BeginQuitEventArgs. |
| [CommandEventArgs](CommandEventArgs.md) | This class provides data for various events of a `Document`. |
| [ConfigurationSectionNameAttribute](ConfigurationSectionNameAttribute.md) | This class defines an attribute that is used to define and retrieve a configuration section name. |
| [DatabaseExtension](DatabaseExtension.md) | This is an extension class for Database. |
| [Document](Document.md) | This class wraps the `AcApDocument` ObjectARX class.Each open drawing will have an associated `Document` object. The `Document` object contains... [more](Document.md) |
| [DocumentActivationChangedEventArgs](DocumentActivationChangedEventArgs.md) | This class provides data for the `DocumentActivationChanged` event of the `DocumentCollection` class. |
| [DocumentBeginCloseEventArgs](DocumentBeginCloseEventArgs.md) | This class provides data for the `BeginDocumentClose` event of a `Document`. |
| [DocumentClosedEventArgs](DocumentClosedEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.DocumentClosedEventArgs. |
| [DocumentCollection](DocumentCollection.md) | This .NET class wraps the `AcApDocManager` ObjectARX class.The `DocumentManager` object is the container for all the document objects (there... [more](DocumentCollection.md) |
| [DocumentCollectionEventArgs](DocumentCollectionEventArgs.md) | This class provides data for various events of the `DocumentCollection` class. |
| [DocumentCollectionExtension](DocumentCollectionExtension.md) |  |
| [DocumentDestroyedEventArgs](DocumentDestroyedEventArgs.md) | This class provides data for the `DocumentDestroyed` event of the `DocumentCollection` class. |
| [DocumentExtension](DocumentExtension.md) |  |
| [DocumentLock](DocumentLock.md) | This class represents a locked document. Objects of this class are created and returned to an application when it calls... [more](DocumentLock.md) |
| [DocumentLockModeChangedEventArgs](DocumentLockModeChangedEventArgs.md) | This class provides data for the `DocumentLockModeChanged` event of the `DocumentCollection` class. |
| [DocumentLockModeChangeVetoedEventArgs](DocumentLockModeChangeVetoedEventArgs.md) | This class provides data for the `DocumentLockModeChangeVetoed` event of the `DocumentCollection` class. |
| [DocumentLockModeWillChangeEventArgs](DocumentLockModeWillChangeEventArgs.md) | This class provides data for the `DocumentLockModeWillChange` event of the `DocumentCollection` class. |
| [DocumentPinStateChangedEventArgs](DocumentPinStateChangedEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.DocumentPinStateChangedEventArgs. |
| [DocumentWindowActivatedEventArgs](DocumentWindowActivatedEventArgs.md) | Used in `DocumentWindowActivated` event as event args. |
| [DocumentWindowCollection](DocumentWindowCollection.md) | Wrapper (wraps AcApDocWindowManager) |
| [DocumentWindowDockedEventArgs](DocumentWindowDockedEventArgs.md) | This class provides data for the `DocumentWindowDocked` event of the `DocumentWindowCollection` class. |
| [DocumentWindowFloatedEventArgs](DocumentWindowFloatedEventArgs.md) | This class provides data for the `DocumentWindowFloated` event of the `DocumentWindowCollection` class. |
| [DocumentWindowFloatedOrDockedEventArgs](DocumentWindowFloatedOrDockedEventArgs.md) | This is the base class for the `DocumentWindowDockedEventArgs,``DocumentWindowFloatedEventArgs`, and `DocumentWindowToBeDockedEventArgs` classes. |
| [DocumentWindowToBeDockedEventArgs](DocumentWindowToBeDockedEventArgs.md) | This class provides data for the `DocumentWindowToBeDocked` event of the `DocumentWindowCollection` class. |
| [EndExtractionEventArgs](EndExtractionEventArgs.md) | This class provides data for the `EndExtraction` event of the `Application.Core` class.**Note:** For APS Design Automation Use only. |
| [InplaceTextEditor](InplaceTextEditor.md) | This .NET class wraps the ObjectARX [AcEdInplaceTextEditor](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcEdInplaceTextEditor.html) class. |
| [InplaceTextEditorSettings](InplaceTextEditorSettings.md) | This wraps the ObjectARX [AcEdInplaceTextEditorSettings](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcEdInplaceTextEditorSettings.html) class. |
| [LayoutSwitchedEventArgs](LayoutSwitchedEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.LayoutSwitchedEventArgs. |
| [LayoutSwitchingEventArgs](LayoutSwitchingEventArgs.md) | This is class Autodesk.AutoCAD.ApplicationServices.LayoutSwitchingEventArgs. |
| [LispWillStartEventArgs](LispWillStartEventArgs.md) | Provides data for the `LispWillStart` event of the `Document`. |
| [LongTransactionManager](LongTransactionManager.md) | This wraps the ObjectARX [AcApLongTransactionManager](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcApLongTransactionManager.html) class |
| [ModelessOperationEventArgs](ModelessOperationEventArgs.md) | Provides data for the `ModelessOperationEnded` and `ModelessOperationWillStart` events. |
| [RecentDocument](RecentDocument.md) | Class represents a recently opened document or drawing. |
| [RecentDocumentCollection](RecentDocumentCollection.md) | This is class Autodesk.AutoCAD.ApplicationServices.RecentDocumentCollection. |
| [RecentDocumentIterator](RecentDocumentIterator.md) | This is class Autodesk.AutoCAD.ApplicationServices.RecentDocumentIterator. |
| [SystemVariableChangedEventArgs](SystemVariableChangedEventArgs.md) | Contains parameters related to system variable events. |
| [SystemVariableChangingEventArgs](SystemVariableChangingEventArgs.md) | Contains parameters related to system variable events. |
| [TabbedDialogEventArgs](TabbedDialogEventArgs.md) | This class contains parameters and operations related to tabbed dialog related events. |
| [TabbedDialogExtension](TabbedDialogExtension.md) | This class contains information necessary to extend a tabbed dialog. |
| [UnknownCommandEventArgs](UnknownCommandEventArgs.md) | Provides data for the `UnknownCommand` event of the `Document`. |
| [UserConfigurationManager](UserConfigurationManager.md) | This class manages global, user profile, and dialog sections of the Windows registry for AutoCAD host applications. |
| [XrefFileLock](XrefFileLock.md) | This .NET class is a wrapper for the ObjectARX `AcEdXrefFileLock` class. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [DocumentLockMode](DocumentLockMode.md) | This .NET enumeration wraps the `AcAp::DocLockMode` ObjectARX enum.Only a very small percentage of developers should be actively setting these... [more](DocumentLockMode.md) |
| [DocumentSaveFormat](DocumentSaveFormat.md) | Save formats possible for documents. Wraps the `AcApDocument::SaveFormat` enum. |

### Interfaces

| Interface | Description |
| --- | --- |
| [IConfigurationSection](IConfigurationSection.md) | This interface can be implemented to create, store, and manage application configuration data in whatever format the application requires. |

### Structures

| Structure | Description |
| --- | --- |
| [DocWindowManagerReactor](DocWindowManagerReactor.md) | This is record Autodesk.AutoCAD.ApplicationServices.DocWindowManagerReactor. |
| [WhoHasInfo](WhoHasInfo.md) | This value class containing information returned from `Application.GetWhoHasInfo()`. |

### Types

| Type | Description |
| --- | --- |
| [BeginExtractionEventHandler](BeginExtractionEventHandler.md) | A delegate implemented by observers that are interested in when the DwgExtractor begins.**Note:** For APS Design Automation Use only.... [more](BeginExtractionEventHandler.md) |
| [DocumentWindowDockedEventHandler](DocumentWindowDockedEventHandler.md) | A delegate implemented by observers that are interested in document window docked events. |
| [DocumentWindowFloatedEventHandler](DocumentWindowFloatedEventHandler.md) | A delegate implemented by observers that are interested in document window floated events. |
| [DocumentWindowToBeDockedEventHandler](DocumentWindowToBeDockedEventHandler.md) | A delegate implemented by observers that are interested in document window to be docked events. |
| [EndExtractionEventHandler](EndExtractionEventHandler.md) | A delegate implemented by observers that are interested in when the DwgExtractor ends.**Note:** For APS Design Automation Use only.... [more](EndExtractionEventHandler.md) |

[Types](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-_Autodesk_AutoCAD_ApplicationServices_14_Types.html)
