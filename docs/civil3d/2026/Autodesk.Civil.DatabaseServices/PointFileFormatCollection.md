This class encapsulates a collection of all the point file formats in the current drawing.
A point file format is required to import points into a drawing.

## Inheritance Hierarchy

SystemObject\
  Autodesk.Civil.DatabaseServicesPointFileFormatCollection\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.8.0.1516

## Syntax

#### C#

```
public class PointFileFormatCollection : IEnumerable<PointFileFormat>,
	IDisposable
```

#### VB

```
Public Class PointFileFormatCollection
	Implements IEnumerable(Of PointFileFormat), IDisposable
```

#### C++

```
public ref class PointFileFormatCollection : IEnumerable<PointFileFormat^>,
	IDisposable
```

The PointFileFormatCollection type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [Count](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/f7ba5600-6a6b-f898-efdc-969549df9a23.htm) | Returns the number of available point file formats. |
|  | [ItemInt32](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/6f0ff04c-a823-21fc-c473-51927c2339c9.htm) |  |
|  | [ItemString](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/7bb370a0-6fb0-272f-3962-c2c955ac52e3.htm) |  |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Dispose](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/a6f04424-20da-5b89-644c-5e9b0f0c396b.htm) | Releases all resources used by the PointFileFormatCollection |
|  | [GetEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/4a5a80e6-9b16-f30b-91bb-b520063562b3.htm) | Implement the method declare in IEnumerable<T> interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetObjectEnumerator](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/fc81f025-df6b-d503-0ed8-5b4df0eff7f6.htm) | Implement the method declare in IEnumerable interface. This method return an enumertor which can be use to enumerate this collection. |
|  | [GetPointFileFormats](https://help.autodesk.com/cloudhelp/2026/ENU/Civil3D-API/files/html/32b1d8c6-21b9-01e2-5c60-62a1a963c231.htm) | Gets the collection of point file formats supported by the specified database. |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
