This class encapsulates a point file format for the current drawing. A drawing typically defines several point file formats, held in
its [PointFileFormatCollection](PointFileFormatCollection.md). A point file format is used by the AddPointFile() methods to import points into a drawing.

## Inheritance Hierarchy

SystemObject\
  SystemMarshalByRefObject\
    DisposableWrapper\
      Autodesk.Civil.DatabaseServicesPointFileFormat\
\
\
**Namespace:** [Autodesk.Civil.DatabaseServices](_index.md)\
**Assembly:** AeccDbMgd (in AeccDbMgd.dll) Version: 13.6.2020.0

## Syntax

#### C#

```
public class PointFileFormat : DisposableWrapper
```

#### VB

```
Public Class PointFileFormat
	Inherits DisposableWrapper
```

#### C++

```
public ref class PointFileFormat : public DisposableWrapper
```

The PointFileFormat type exposes the following members.

## Properties

|  | Name | Description |
| --- | --- | --- |
|  | [CommentTag](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/3de80f47-2929-aa8a-eaca-f7b45d25a466.htm) | Gets the tag for descriptive text in the point data file. |
|  | [Delimiter](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/c99d5e93-83b3-0b7d-4d91-f907c04425a2.htm) | Gets the delimiter used to separate values in the point data file. |
|  | [FileExtension](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5f9fba0f-8e15-9a78-1394-a362efafde50.htm) | Gets the default file extension of the point data file using this format. |
|  | [FileFormatType](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/5d62a4ea-ca83-8cc5-cc83-9888b39682af.htm) | Gets the point file format type. |
|  | [Name](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/02d049c0-973b-4ef8-cf48-6073e0c2557b.htm) | Gets the point file format name. |

## Methods

|  | Name | Description |
| --- | --- | --- |
|  | [Equals](https://help.autodesk.com/cloudhelp/2024/ENU/Civil3D-API/files/html/b2876dce-252d-e9c2-76f4-8768084c3921.htm) | (Overrides DisposableWrapper.Equals(Object)) |

## See Also

#### Reference

[Autodesk.Civil.DatabaseServices Namespace](_index.md)
