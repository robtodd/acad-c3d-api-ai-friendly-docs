### Description

This is namespace Autodesk.AutoCAD.Runtime.

### Dynamic-Link Library (DLL)

AcCoreMgd.dll and AcDbMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [CommandClassAttribute](CommandClassAttribute.md) | This custom attribute class is used to mark a type as the application's command class. A CommandClass attribute may be... [more](CommandClassAttribute.md) |
| [CommandMethodAttribute](CommandMethodAttribute.md) | This class marks an instance or static function as a command. Command methods may be defined only in a class... [more](CommandMethodAttribute.md) |
| [Converter](Converter.md) | This class converts angular and distance numerical values to string values, and vice versa. |
| [DeferredAssemblyLoadEventArgs](DeferredAssemblyLoadEventArgs.md) | This is class Autodesk.AutoCAD.Runtime.DeferredAssemblyLoadEventArgs. |
| [Dictionary](Dictionary.md) | This .NET class wraps the `AcRxDictionary` ObjectARX class.This class maintains a collection of pointers to an `Object`, with... [more](Dictionary.md) |
| [DisposableWrapper](DisposableWrapper.md) | This class implements the `IDisposable` interface and is the common base class for all ObjectARX managed wrapper classes. It provides... [more](DisposableWrapper.md) |
| [DynamicLinker](DynamicLinker.md) | This .NET class wraps the `AcRxDynamicLinker` ObjectARX class.There is one and only one `DynamicLinker` class object and it is... [more](DynamicLinker.md) |
| [DynamicLinkerEventArgs](DynamicLinkerEventArgs.md) |  |
| [EnvVarExistsConditionAttribute](EnvVarExistsConditionAttribute.md) | This is class Autodesk.AutoCAD.Runtime.EnvVarExistsConditionAttribute. |
| [Exception](Exception.md) | This class provides a container for an `ObjectARX Acad.ErrorStatus` enumerator value.This should only be used when you are certain... [more](Exception.md) |
| [ExtensionApplicationAttribute](ExtensionApplicationAttribute.md) | This class defines a custom attribute that marks an assembly as an ObjectDBX/AutoCAD extension. The type that this attribute represents... [more](ExtensionApplicationAttribute.md) |
| [ExtensionLoader](ExtensionLoader.md) | Class used to load an extension, the caller can supply an alternative `ExtensionApplicationHolder`. |
| [ExtractOption](ExtractOption.md) | Specifies the extraction types. |
| [Factory](Factory.md) | This is class Autodesk.AutoCAD.Runtime.Factory. |
| [FileExistsConditionAttribute](FileExistsConditionAttribute.md) | This class defines a custom attribute that marks an assembly if the file exists. |
| [FileOperations](FileOperations.md) | This .NET class wraps the `AcDbFileOperationReactor` ObjectARX class which is used to get all DWG/DXF file open and close operations.... [more](FileOperations.md) |
| [FileOperationsEventArgs](FileOperationsEventArgs.md) | Contains file operations event data. |
| [Interop](Interop.md) | This class provides interoperability capabilities for managed classes. |
| [JavaScriptCallbackAttribute](JavaScriptCallbackAttribute.md) | This is class Autodesk.AutoCAD.Runtime.JavaScriptCallbackAttribute. |
| [JavaScriptClassAttribute](JavaScriptClassAttribute.md) | This is class Autodesk.AutoCAD.Runtime.JavaScriptClassAttribute. |
| [LispFunctionAttribute](LispFunctionAttribute.md) | This class extends the `Attribute` and `ICommandLine` interfaces. It defines the attributes for a Lisp callable function. |
| [Marshaler](Marshaler.md) | This class provides utility methods for converting bitmaps and subentity paths between managed objects and unmanaged pointers. It is provided... [more](Marshaler.md) |
| [Overrule](Overrule.md) | This .NET class wraps the ObjectARX class [AcRxOverrule](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-RefGuide/files/OARX-RefGuide-AcRxOverrule.html). |
| [PerDocumentClassAttribute](PerDocumentClassAttribute.md) | This custom attribute class is used to mark a type so that an instance of that type will be instantiated... [more](PerDocumentClassAttribute.md) |
| [PointCloudExtractor](PointCloudExtractor.md) | This wraps the AcPointCloudExtractor, which can extract point cloud in a plan and output line/pline. |
| [PointCloudExtractResult](PointCloudExtractResult.md) | Provides the point cloud line extraction result. |
| [ProfileCurve2d](ProfileCurve2d.md) | This wraps the profile curve2d, which is the output of basic elements of point cloud extraction result. |
| [ProgressMeter](ProgressMeter.md) | This .NET class wraps the `AcDbHostApplicationProgressMeter` ObjectARX class.At various points, the database code will attempt to either create a... [more](ProgressMeter.md) |
| [Registry](Registry.md) | This is class Autodesk.AutoCAD.Runtime.Registry. |
| [RegistryKey](RegistryKey.md) | This is class Autodesk.AutoCAD.Runtime.RegistryKey. |
| [RuntimeSystem](RuntimeSystem.md) | This class initializes the application host services and the runtime factories that produce managed ObjectARX objects for an AutoCAD managed... [more](RuntimeSystem.md) |
| [RXClass](RXClass.md) | This .NET class wraps the `AcRxClass` ObjectARX class.`Class` objects (actually objects of an internal class derived from `Class`,... [more](RXClass.md) |
| [RXObject](RXObject.md) | This .NET class wraps the `AcRxObject` ObjectARX class.`Object` is a base class for classes whose objects require runtime-identifiable classes,... [more](RXObject.md) |
| [SecuredApplicationAttribute](SecuredApplicationAttribute.md) | This attribute is used to grant access to ObjectDBX. It encapsulates information about the caller's license and digital signature, as... [more](SecuredApplicationAttribute.md) |
| [SynchronizationContext](SynchronizationContext.md) | This is class Autodesk.AutoCAD.Runtime.SynchronizationContext. |
| [SystemObjects](SystemObjects.md) | This class provides access to the Class Dictionary, Service Dictionary, and Dynamic Linker system objects. |
| [SystemVariableEnumerator](SystemVariableEnumerator.md) | This class provides a way to iterator over all of the public system variables and get their names, data type,... [more](SystemVariableEnumerator.md) |
| [UnhandledExceptionFilter](UnhandledExceptionFilter.md) | This is class Autodesk.AutoCAD.Runtime.UnhandledExceptionFilter. |
| [Utilities](Utilities.md) | This is class Autodesk.AutoCAD.Runtime.Utilities. |
| [Variable](Variable.md) | Represents a variable in the system. Variables are a convenient way to advertise arbitrary state to other parts of the... [more](Variable.md) |
| [VariableChangedEventArgs](VariableChangedEventArgs.md) | Provides more information in conjunction with AcRxVariableReactor::changed event. |
| [VariableChangingEventArgs](VariableChangingEventArgs.md) | Contains variable changing event data. |
| [Variables](Variables.md) | A singleton instance of this collection represents all variables in the system. |
| [WrapperAttribute](WrapperAttribute.md) | This class defines an attribute that identifies the corresponding wrapped ObjectARX class or member. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [AngularUnitFormat](AngularUnitFormat.md) | This enum indexes the available formats for expressing angular units. |
| [CommandFlags](CommandFlags.md) | Members of this enumeration represent values that can be passed as the `commandFlags` argument of the `AcEdCommandStack.addCommand()` ObjectARX function.`AcEdCommandStack.addCommand()... more` |
| [DistanceUnitFormat](DistanceUnitFormat.md) | This enum indexes the available formats for expressing distance units. |
| [ErrorStatus](ErrorStatus.md) | Defines Acad error statuses. |
| [ExtractionType](ExtractionType.md) | Specifies the extraction type: outline or floorplan. |
| [LispDataType](LispDataType.md) | This class enumerates the valid Lisp data types. |
| [ProfileCurveType](ProfileCurveType.md) | Specifies the extraction curve type. |

### Interfaces

| Interface | Description |
| --- | --- |
| [ICommandLineCallable](ICommandLineCallable.md) | This interface defines commands that can be called on a command line. |
| [ICondition](ICondition.md) | This is a conditional evaluation interface. |
| [IExtensionApplication](IExtensionApplication.md) | This is class Autodesk.AutoCAD.Runtime.IExtensionApplication. |
| [IJavaScriptCallable](IJavaScriptCallable.md) | This is class Autodesk.AutoCAD.Runtime.IJavaScriptCallable. |
| [IMenuItem](IMenuItem.md) | This is class Autodesk.AutoCAD.Runtime.IMenuItem. |
| [IPointCloudExtractionProgressCallback](IPointCloudExtractionProgressCallback.md) | Specifies the call for the point cloud line extraction process. |

### Types

| Type | Description |
| --- | --- |
| [DeferredAssemblyLoadEventHandler](DeferredAssemblyLoadEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.DeferredAssemblyLoadEventHandler. |
| [FileHasClosedEventHandler](FileHasClosedEventHandler.md) | A delegate implemented by observers that are interested in file closing events. |
| [FileOpenAbortedEventHandler](FileOpenAbortedEventHandler.md) | A delegate implemented by observers that are interested in aborted file opening events. |
| [FileWillOpenEventHandler](FileWillOpenEventHandler.md) | A delegate implemented by observers that are interested in file opening events. |
| [ModuleLoadAbortedEventHandler](ModuleLoadAbortedEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleLoadAbortedEventHandler. |
| [ModuleLoadedEventHandler](ModuleLoadedEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleLoadedEventHandler. |
| [ModuleLoadingEventHandler](ModuleLoadingEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleLoadingEventHandler. |
| [ModuleUnloadAbortedEventHandler](ModuleUnloadAbortedEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleUnloadAbortedEventHandler. |
| [ModuleUnloadedEventHandler](ModuleUnloadedEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleUnloadedEventHandler. |
| [ModuleUnloadingEventHandler](ModuleUnloadingEventHandler.md) | This is type Autodesk.AutoCAD.Runtime.ModuleUnloadingEventHandler. |
| [ShowExceptionDialogHandler](ShowExceptionDialogHandler.md) | This is type Autodesk.AutoCAD.Runtime.ShowExceptionDialogHandler. |
| [VariableChangedEventHandler](VariableChangedEventHandler.md) | A delegate implemented by observers that are interested in variable changed events. |
| [VariableChangingEventHandler](VariableChangingEventHandler.md) | A delegate implemented by observers that are interested in variable changing events. |

[Types](https://help.autodesk.com/cloudhelp/2025/ENU/OARX-ManagedRefGuide/files/OARX-ManagedRefGuide-_Autodesk_AutoCAD_Runtime_14_Types.html)
