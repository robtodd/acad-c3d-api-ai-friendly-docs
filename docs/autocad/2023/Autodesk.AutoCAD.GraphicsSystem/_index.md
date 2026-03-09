### Description

This is namespace Autodesk.AutoCAD.GraphicsSystem.

### Dynamic-Link Library (DLL)

AcCoreMgd.dll and AcDbMgd.dll

### Classes

| Class | Description |
| --- | --- |
| [CertificationData](CertificationData.md) | This is class Autodesk.AutoCAD.GraphicsSystem.CertificationData. |
| [Configuration](Configuration.md) | This .NET class wraps the `AcGsConfig` ObjectARX class.The `Configuration` object is used to configure the GS. This class is... [more](Configuration.md) |
| [Device](Device.md) | This .NET class wraps the `AcGsDevice` ObjectARX class.`Device` is an abstraction of a drawing surface and encapsulates the underlying... [more](Device.md) |
| [EffectStatus](EffectStatus.md) | This is class Autodesk.AutoCAD.GraphicsSystem.EffectStatus. |
| [GraphicsKernel](GraphicsKernel.md) | This .NET class wraps the `AcGsGraphicsKernel` ObjectARX class.The `GraphicsKernel` is used in graphics system (GS) for initialization and shutdown.... [more](GraphicsKernel.md) |
| [KernelDescriptor](KernelDescriptor.md) | This wraps the AcGsKernelDescriptor class. Effectively an array of UniqueString objects that describes the Graphics System Kernel. |
| [Manager](Manager.md) | This .NET class wraps the `AcGsManager` ObjectARX class.The `Manager` interface provides services that helps to hide the details of... [more](Manager.md) |
| [Manager2](Manager2.md) | The `Manager2` class extends the functionality of the `Manager` class and provides services that help to hide the details of... [more](Manager2.md) |
| [Model](Model.md) | This .NET class wraps the `AcGsModel` ObjectARX class.The `Model` class is an abstraction of a database. This database may... [more](Model.md) |
| [Node](Node.md) | This .NET class wraps the `AcGsNode` ObjectARX class. `AcGsNode` represents a node in the GS. |
| [View](View.md) | This .NET class wraps the `View` ObjectARX class.An `View` object corresponds to a portion of a GUI window, a... [more](View.md) |
| [ViewEventArgs](ViewEventArgs.md) | This is a container for the `Autodesk.AutoCAD.GraphicsSystem.View` object. |
| [ViewUpdateEventArgs](ViewUpdateEventArgs.md) | Event args class to support Manager.ViewToBeUpdated and Manager.ViewWasUpdated events. |

### Enumerations

| Enumeration | Description |
| --- | --- |
| [DefaultLightingType](DefaultLightingType.md) | Describes the number lights by default. |
| [DegradationChannel](DegradationChannel.md) | This .NET class wraps the `AcGsConfig::DegradationChannel` ObjectARX class.It describes the degradation options for the Graphics System. |
| [EffectListType](EffectListType.md) | This is record Autodesk.AutoCAD.GraphicsSystem.EffectListType. |
| [ErrorStatus](ErrorStatus.md) | This .NET enum wraps the `GS::ErrorStatus` ObjectARX enum. It contains values for defining error codes in the 3D Graphics System.... [more](ErrorStatus.md) |
| [Handedness](Handedness.md) | This .NET enum wraps the `AcGsConfig::Handedness` ObjectARX enum. It deals with the handedness of the data passed in to the... [more](Handedness.md) |
| [HighlightStyle](HighlightStyle.md) | This .NET enum wraps the `GS::HighlightStyle` ObjectARX enum. It enumerates the various highlight styles. |
| [InvalidationHint](InvalidationHint.md) | This .NET enum wraps the `AcGsModel::InvalidationHint` ObjectARX enum. It tells the Graphic System how to process the invalidate method. |
| [LinePattern](LinePattern.md) | This .NET enum wraps the `AcGs.LinePattern` ObjectARX enum. It represents line patterns whose displays are not affected by zoom level.... [more](LinePattern.md) |
| [LineWeight](LineWeight.md) | This is record Autodesk.AutoCAD.GraphicsSystem.LineWeight. |
| [Projection](Projection.md) | This .NET enum wraps the `AcGiMapper::Projection` ObjectARX enum.This enumeration provides values that describe the mapping projection of the mapper.... [more](Projection.md) |
| [Quality](Quality.md) | This .NET class wraps the `AcGsConfig::Quality` ObjectARX class.It contains values for adjusting the transparency in order to improve image... [more](Quality.md) |
| [RendererType](RendererType.md) | This .NET enum wraps the `AcGsDevice.RendererType` ObjectARX enum. This enum's values control a renderer type set by an `Device`.... [more](RendererType.md) |
| [RenderType](RenderType.md) | This .NET enum wraps the `AcGsModel::RenderType` ObjectARX enum. It provides a hint to the Graphic System about how the model's... [more](RenderType.md) |
| [FeatureModeType](FeatureModeType.md) | This enumeration describes hardware feature configuration mode types. |
| [ViewUpdateFlags](ViewUpdateFlags.md) | This enum defines view update flags, providing context to the view update reactor methods. |

### Structures

| Structure | Description |
| --- | --- |
| [ClientViewInfo](ClientViewInfo.md) | This .NET class wraps the `AcGsClientViewInfo` ObjectARX class.`ClientViewInfo` contains the viewport ID, AutoCAD window ID, viewport object ID, and... [more](ClientViewInfo.md) |
| [DriverInfo](DriverInfo.md) | This class contains the Graphics system driver information. |
| [StereoParameters](StereoParameters.md) | This class is a container for the `GraphicsSystem.View.StereoParameters` properties. |
| [ViewportBorderProperties](ViewportBorderProperties.md) | This class is a container for the `GraphicsSystem.View.ViewportBorderProperties` properties. |
